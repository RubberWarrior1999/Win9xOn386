"""Win9xOn386: offline Windows 98 FE, 98 SE and Me media builder."""
from pathlib import Path
import argparse,json,sys

def main():
    # Windowed frozen processes have no standard streams. A GUI worker writes
    # progress to its parent's private log instead of invoking external Python.
    if '--worker-log' in sys.argv:
        i=sys.argv.index('--worker-log')
        if i+1>=len(sys.argv):raise ValueError('Missing worker log path')
        stream=Path(sys.argv[i+1]).open('w',encoding='utf-8',buffering=1)
        sys.stdout=sys.stderr=stream
        del sys.argv[i:i+2]
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--auto',action='store_true',help='Detect the original ISO and choose new adjacent output/work paths');p.add_argument('--profile',choices=['98fe','98se','me'],default='98fe');p.add_argument('--source',type=Path);p.add_argument('--work',type=Path);p.add_argument('--output',type=Path);p.add_argument('--boot-image',type=Path);p.add_argument('--python-modules',type=Path);p.add_argument('--gui',action='store_true');p.add_argument('--list-profiles',action='store_true');p.add_argument('--resume-master',type=Path);p.add_argument('--extract-startup',type=Path,metavar='RETAINED_ISO');p.add_argument('--reserve-gib',type=float,default=10);p.add_argument('--max-new-gib',type=float,default=8);a=p.parse_args();app=Path(__file__).resolve().parent
    if a.python_modules:sys.path.insert(0,str(a.python_modules.resolve(strict=True)))
    if a.list_profiles:
        for path in sorted((app/'profiles').glob('*.json')):
            info=json.loads(path.read_text());checks=' '.join(k+'='+info['source'][k] for k in ('sha256','sha1','md5') if k in info['source']);print(info['id'],info['display_name'],checks)
        return 0
    if a.gui:
        from win9x.gui import start
        start(app,vars(a));return 0
    if a.extract_startup:
        if not a.output:p.error('--output is required for startup-image extraction')
        from win9x.media import extract_startup
        info=json.loads((app/'profiles'/(a.profile+'.json')).read_text(encoding='utf-8'))
        print(json.dumps(extract_startup(a.extract_startup,a.output,info['boot']),indent=2));return 0
    if a.auto:
        if not a.source:p.error('--source is required')
        from win9x.automatic import detect_profile,plan_paths
        a.profile=detect_profile(app,a.source)
        if a.boot_image:p.error('--auto does not accept a separate startup image')
        if not a.work or not a.output:
            if a.work or a.output:p.error('Specify both --work and --output, or neither')
            a.work,a.output=plan_paths(a.source)
        print('Detected profile:',a.profile,flush=True)
        print('Output ISO:',a.output,flush=True)
        print('Build workspace:',a.work,flush=True)
    from win9x.engine import Builder,resume_master
    if a.resume_master:
        if not a.output:p.error('--output is required')
        result=resume_master(a.resume_master,a.output,reserve_gib=a.reserve_gib)
    else:
        if not all((a.source,a.work,a.output)):p.error('--source, --work and --output are required')
        result=Builder(app,a.profile,a.source,a.work,a.output,a.boot_image,reserve_gib=a.reserve_gib,max_new_gib=a.max_new_gib).run()
    print(json.dumps(result,indent=2));return 0

if __name__=='__main__':
    try:raise SystemExit(main())
    except (ValueError,OSError,RuntimeError) as error:
        print(type(error).__name__+': '+str(error),file=sys.stderr);raise SystemExit(1)
