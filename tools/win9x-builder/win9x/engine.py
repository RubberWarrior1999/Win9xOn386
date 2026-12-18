"""One offline engine for the CLI and GUI, with certified mastering checkpoints."""
from pathlib import Path
from datetime import datetime,timezone
import importlib.metadata,json,math,os,shutil,sys,time
from . import media,cabbuild,recipe,source_identity
from .util import relative_name,within,read_json,write_json,check_file,digest,independent_paths

def epoch(value):return int(datetime.fromisoformat(value.replace('Z','+00:00')).timestamp())

def require_mastering_library():
    try:version=importlib.metadata.version('pycdlib')
    except importlib.metadata.PackageNotFoundError:raise ValueError('Install pycdlib 1.22.0 or select its existing Python module directory') from None
    if version!='1.22.0':raise ValueError('The validated pycdlib version is 1.22.0')

class Builder:
    def __init__(self,app,profile,source,work,output,boot_image=None,log=print,reserve_gib=10,max_new_gib=8,budget_root=None):
        self.app=Path(app).resolve();self.profile_id=profile
        if profile not in ('98fe','98se','me'):raise ValueError('Unknown system profile')
        self.profile=read_json(self.app/'profiles'/(profile+'.json'))
        if self.profile.get('boot',{}).get('construction'):
            self.profile['_startup_recipe']=str(within(self.app,self.profile['boot']['construction']))
        if self.profile.get('format')!='win9xon386-profile-v1' or self.profile.get('id')!=profile:raise ValueError('Profile identity mismatch')
        if sys.platform!='win32' or sys.version_info<(3,12):raise ValueError('Windows with Python 3.12+ is required')
        require_mastering_library()
        self.source,self.work,self.output=independent_paths(source,work,output)
        if self.output.suffix.casefold()!='.iso':raise ValueError('Choose an output with the .iso extension')
        if not self.source.is_file():raise ValueError('Choose the matching original ISO file')
        self.boot=Path(boot_image).resolve() if boot_image else None;self.log=log
        self.source_identity=source_identity.verify(self.source,self.profile['source'])
        media.check_volume(self.source)
        if self.profile['boot'].get('external_asset_required') and not self.boot:raise ValueError('Choose the matching startup floppy for this profile')
        if self.boot:check_file(self.boot,self.profile['boot'])
        self.rules={}
        for item in self.profile['components']:
            name=item['name'].casefold();relative_name(name)
            if name in self.rules:raise ValueError('Duplicate component recipe')
            rule=read_json(within(self.app,item['recipe']))
            if rule['system']!=profile or rule['module'].casefold()!=name or rule['input_sha256']!=item['input_sha256'] or rule['output_sha256']!=item['output_sha256']:raise ValueError('Component recipe identity mismatch')
            self.rules[name]=rule
        self.setup=read_json(within(self.app,self.profile['installer']['recipe']))
        if self.setup['system']!=profile:raise ValueError('Installer recipe profile mismatch')
        if not all(math.isfinite(v) and v>0 for v in (reserve_gib,max_new_gib)):raise ValueError('Storage limits must be positive finite GiB values')
        self.reserve=int(reserve_gib*2**30);self.maximum=int(max_new_gib*2**30);self.budget_root=Path(budget_root).resolve() if budget_root else self.work
        self.state=dict(format='win9xon386-build-state-v1',profile=profile,source_identity=self.source_identity,started_UTC=datetime.now(timezone.utc).isoformat(),status='preflight',completed=[],VM_started=False,host_registry_modified=False,clean_install_validated=False)
        # Snapshot streams the disc: only the floppy and small namespace map
        # are written here. CAB and ISO stages reserve their own larger bounds.
        self.storage=[];self.budget(16*1024*1024)

    def event(self,message):
        self.log(message)
        if self.work.exists():
            with (self.work/'BUILD.log').open('a',encoding='utf-8') as f:f.write(datetime.now(timezone.utc).isoformat()+' '+message+'\n')
    def checkpoint(self,stage):
        self.state.update(status=stage,updated_UTC=datetime.now(timezone.utc).isoformat());self.state['completed'].append(stage);write_json(self.work/'BUILD-STATE.json',self.state)
    def budget(self,extra=0):
        free=min(shutil.disk_usage(self.work.parent).free,shutil.disk_usage(self.output.parent).free)
        used=sum(p.stat().st_size for p in self.budget_root.rglob('*') if p.is_file()) if self.budget_root.exists() else 0
        for p in [self.output,self.output.with_suffix(self.output.suffix+'.partial')]:
            if p.exists() and not p.is_relative_to(self.budget_root):used+=p.stat().st_size
        self.storage.append(dict(UTC=datetime.now(timezone.utc).isoformat(),free_bytes=free,project_bytes=used,prospective_bytes=extra))
        if free<self.reserve+extra:raise ValueError('Insufficient free space for this stage plus the configured reserve')
        if used+extra>self.maximum:raise ValueError('Project storage budget reached; keep the checkpoint and logs')

    def run(self):
        self.work.mkdir();write_json(self.work/'PROFILE.json',self.profile)
        try:
            self.event('Reading original ISO and certifying namespace aliases')
            manifest=media.snapshot(self.source,self.work,self.profile,self.boot,self.event);self.checkpoint('source-certified')
            main=self.profile['cabinet_directory'].casefold()
            cabinet_bytes=sum(row['bytes'] for row in manifest['files'] if len(row['logical'].split('/'))==2 and row['logical'].split('/')[0].casefold()==main and row['logical'].casefold().endswith('.cab'))
            self.budget(cabinet_bytes+16*1024*1024);cabdir=self.work/'original-cabinets';cabdir.mkdir();cabrows={}
            with self.source.open('rb') as stream:
                for row in manifest['files']:
                    parts=row['logical'].split('/')
                    if len(parts)==2 and parts[0].casefold()==main and parts[1].lower().endswith('.cab'):
                        name=parts[1].upper()
                        if name in cabrows:raise ValueError('Ambiguous source cabinet')
                        data=media.read_extent(stream,row['offset'],row['bytes']);path=cabdir/name
                        with path.open('xb') as out:out.write(data)
                        if digest(path)!=row['sha256']:raise ValueError('Cabinet extraction identity changed')
                        cabrows[name]=row
            self.checkpoint('original-cabinets')
            outputs,summary=cabbuild.build(cabdir,self.rules,self.work/'cabinet-build',self.event,self.budget,self.profile.get('opaque_cabinets',{}))
            overrides={cabrows[n]['iso_path']:p for n,p in outputs.items()}
            installer=[r for r in manifest['files'] if r['logical'].casefold()==self.profile['installer']['path'].casefold()]
            if len(installer)!=1:raise ValueError('Missing or ambiguous installer')
            row=installer[0]
            with self.source.open('rb') as f:old=media.read_extent(f,row['offset'],row['bytes'])
            new=recipe.apply(old,self.setup);target=self.work/'installer.bin'
            with target.open('xb') as f:f.write(new)
            overrides[row['iso_path']]=target;self.checkpoint('components-certified')
            items={name:dict(path=str(path.relative_to(self.work)).replace('\\','/'),bytes=path.stat().st_size,sha256=digest(path)) for name,path in overrides.items()}
            checkpoint=dict(format='win9xon386-master-v1',profile=self.profile_id,source=dict(path=str(self.source),**self.source_identity),source_map=dict(path='SOURCE-MAP.json',bytes=(self.work/'SOURCE-MAP.json').stat().st_size,sha256=digest(self.work/'SOURCE-MAP.json')),overrides=items,volume=self.profile['iso']['volume_id'],epoch=epoch(self.profile['iso']['epoch']),boot=dict(path='startup.img',bytes=manifest['boot']['bytes'],sha256=manifest['boot']['sha256']))
            write_json(self.work/'MASTER-INPUTS.json',checkpoint);self.checkpoint('master-inputs-certified')
            result=media.master(manifest,overrides,self.work,self.output,checkpoint['volume'],checkpoint['epoch'],self.event,self.budget)
            self.state.update(iso=result,cabinets=summary,storage=self.storage);self.checkpoint('complete');write_json(self.output.with_suffix('.iso.build.json'),self.state)
            with self.output.with_suffix('.iso.sha256').open('x',encoding='utf-8') as f:f.write(result['sha256']+'  '+self.output.name+'\n')
            return self.state
        except Exception as error:
            self.state.update(status='incomplete',error=type(error).__name__+': '+str(error),storage=self.storage);write_json(self.work/'BUILD-STATE.json',self.state);self.event(self.state['error']);raise

def resume_master(work,output,log=print,reserve_gib=10):
    require_mastering_library()
    if not math.isfinite(reserve_gib) or reserve_gib<=0:raise ValueError('Reserve must be a positive finite GiB value')
    work=Path(work).resolve();output=Path(output).resolve();cp=read_json(work/'MASTER-INPUTS.json')
    if output.suffix.casefold()!='.iso':raise ValueError('Choose an output with the .iso extension')
    if cp.get('format')!='win9xon386-master-v1':raise ValueError('Invalid mastering checkpoint')
    if any(p.exists() for p in [output,output.with_suffix(output.suffix+'.partial'),output.with_suffix(output.suffix+'.build.json'),output.with_suffix(output.suffix+'.sha256')]) or output.is_relative_to(work):raise ValueError('Choose a new output outside the workspace')
    source=Path(cp['source']['path']).resolve()
    if source==output:raise ValueError('Output cannot replace the source')
    check_file(source,cp['source']);check_file(within(work,cp['source_map']['path']),cp['source_map']);check_file(within(work,cp['boot']['path']),cp['boot'])
    manifest=read_json(work/cp['source_map']['path']);overrides={}
    if Path(manifest['source']).resolve()!=source:raise ValueError('Source map and checkpoint disagree')
    for name,row in cp['overrides'].items():
        path=within(work,row['path']);check_file(path,row);overrides[name]=path
    def budget(extra=0):
        if shutil.disk_usage(output.parent).free<reserve_gib*2**30+extra:raise ValueError('Insufficient mastering space and reserve')
    lock=work/'MASTER.lock';fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
    try:
        os.write(fd,str(os.getpid()).encode());os.close(fd);result=media.master(manifest,overrides,work,output,cp['volume'],cp['epoch'],log,budget);write_json(output.with_suffix('.iso.build.json'),dict(profile=cp['profile'],resumed_master_only=True,iso=result));return result
    finally:lock.unlink()
