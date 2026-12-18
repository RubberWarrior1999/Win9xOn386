"""Win9xOn386 window; the worker uses the same checked command-line engine."""
from pathlib import Path
import json,os,queue,re,subprocess,sys,tempfile,threading,time,tkinter as tk
from tkinter import ttk,filedialog,messagebox

class Application:
    def __init__(self,root,app,defaults=None):
        self.root=root;self.app=Path(app);self.defaults=defaults or {};self.running=False;self.events=queue.Queue()
        root.title('Win9xOn386');root.geometry('900x640');root.minsize(760,560)
        frame=ttk.Frame(root,padding=16);frame.pack(fill='both',expand=True);frame.columnconfigure(1,weight=1);frame.rowconfigure(10,weight=1)
        ttk.Label(frame,text='Win9xOn386',font=('Segoe UI',20,'bold')).grid(row=0,column=0,columnspan=3,sticky='w')
        ttk.Label(frame,text='Windows 98 FE · Windows 98 SE · Windows Me').grid(row=1,column=0,columnspan=3,sticky='w',pady=(0,10))
        self.profiles={}
        for key in ('98fe','98se','me'):
            info=json.loads((self.app/'profiles'/(key+'.json')).read_text(encoding='utf-8'));self.profiles[info['display_name']]=(key,info)
        selected=next(n for n,(k,i) in self.profiles.items() if k==self.defaults.get('profile','98fe'))
        self.profile=tk.StringVar(value=selected);ttk.Label(frame,text='Sistema destino').grid(row=2,column=0,sticky='w')
        self.selector=ttk.Combobox(frame,textvariable=self.profile,values=list(self.profiles),state='readonly');self.selector.grid(row=2,column=1,columnspan=2,sticky='ew',padx=(8,0));self.selector.bind('<<ComboboxSelected>>',self.selected)
        self.values={};self.controls=[self.selector]
        fields=[('source','ISO original','file'),('boot-image','Disquete de inicio (FE/Me)','file'),('work','Carpeta de trabajo nueva','newdir'),('output','ISO de salida nueva','save'),('python-modules','Módulos Python (opcional)','dir')]
        if getattr(sys,'frozen',False):fields=[f for f in fields if f[0]!='python-modules']
        for row,(key,label,kind) in enumerate(fields,3):
            ttk.Label(frame,text=label).grid(row=row,column=0,sticky='w',pady=5)
            self.values[key]=tk.StringVar(value=str(self.defaults.get(key.replace('-','_')) or ''))
            entry=ttk.Entry(frame,textvariable=self.values[key]);entry.grid(row=row,column=1,sticky='ew',padx=8)
            button=ttk.Button(frame,text='Elegir…',command=lambda k=key,t=kind:self.browse(k,t));button.grid(row=row,column=2)
            self.controls.extend([entry,button])
        self.note=ttk.Label(frame,text='',wraplength=850);self.note.grid(row=8,column=0,columnspan=3,sticky='w',pady=8)
        self.progress=ttk.Progressbar(frame,mode='indeterminate');self.progress.grid(row=9,column=0,columnspan=3,sticky='ew',pady=(0,8))
        self.log=tk.Text(frame,height=15,wrap='word',state='disabled');self.log.grid(row=10,column=0,columnspan=3,sticky='nsew')
        self.button=ttk.Button(frame,text='Crear ISO',command=self.build);self.button.grid(row=11,column=2,sticky='e',pady=(12,0))
        self.status=ttk.Label(frame,text='Listo');self.status.grid(row=11,column=0,columnspan=2,sticky='w')
        self.selected();root.protocol('WM_DELETE_WINDOW',self.close);root.after(100,self.pump)

    def selected(self,event=None):
        key,info=self.profiles[self.profile.get()]
        text='El 386 utiliza la ruta compatible y el 486 o superior conserva la ruta nativa. Medios experimentales; instalación limpia pendiente de validación.'
        if info['boot'].get('external_asset_required'):text+=' Este perfil requiere tu imagen de disquete de inicio compatible.'
        if not info['validation']['original_ISO_build']:text+=' Construcción con este medio completo pendiente de validación.'
        self.note.configure(text=text)
    def browse(self,key,kind):
        if kind=='file':path=filedialog.askopenfilename()
        elif kind=='dir':path=filedialog.askdirectory()
        elif kind=='newdir':
            parent=filedialog.askdirectory(title='Elegir carpeta padre; se añadirá Win9xOn386-build');path=str(Path(parent)/'Win9xOn386-build') if parent else ''
        else:path=filedialog.asksaveasfilename(defaultextension='.iso',filetypes=[('ISO','*.iso')])
        if path:self.values[key].set(path)
    def command(self):
        key,info=self.profiles[self.profile.get()]
        required=['source','work','output']+(['boot-image'] if info['boot'].get('external_asset_required') else [])
        if any(not self.values[k].get().strip() for k in required):raise ValueError('Completa las rutas obligatorias para este sistema.')
        command=[sys.executable] if getattr(sys,'frozen',False) else [sys.executable,'-u','-X','utf8',str(self.app/'build_iso.py')]
        command.extend(['--profile',key])
        command.extend(['--reserve-gib',str(self.defaults.get('reserve_gib',10)),'--max-new-gib',str(self.defaults.get('max_new_gib',8))])
        for k,v in self.values.items():
            value=v.get().strip()
            if value and (k!='boot-image' or info['boot'].get('external_asset_required')):command.extend(['--'+k,value])
        return command
    def build(self):
        if self.running:return
        try:command=self.command()
        except ValueError as e:messagebox.showerror('Faltan datos',str(e));return
        self.running=True;self.button.configure(state='disabled');self.status.configure(text='Creando y verificando…');self.progress.configure(mode='indeterminate');self.progress.start(12)
        for widget in self.controls:widget.configure(state='disabled')
        threading.Thread(target=self.worker,args=(command,),daemon=True).start()
    def worker(self,command):
        logfile=None
        try:
            flags=getattr(subprocess,'CREATE_NO_WINDOW',0)
            if getattr(sys,'frozen',False):
                fd,logfile=tempfile.mkstemp(prefix='Win9xOn386-worker-',suffix='.log');os.close(fd)
                with subprocess.Popen(command+['--worker-log',logfile],creationflags=flags) as p:
                    with open(logfile,encoding='utf-8',errors='replace') as stream:
                        while True:
                            chunk=stream.read()
                            if chunk:self.events.put(chunk)
                            if p.poll() is not None:
                                chunk=stream.read()
                                if chunk:self.events.put(chunk)
                                break
                            time.sleep(0.1)
                    self.events.put(('done',p.returncode))
                return
            with subprocess.Popen(command,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace',creationflags=flags) as p:
                for line in p.stdout:self.events.put(line)
                self.events.put(('done',p.wait()))
        except Exception as e:self.events.put(str(e)+'\n');self.events.put(('done',1))
        finally:
            if logfile:Path(logfile).unlink(missing_ok=True)
    def pump(self):
        try:
            while True:
                item=self.events.get_nowait()
                if isinstance(item,tuple):
                    self.running=False;self.button.configure(state='normal');self.progress.stop()
                    self.status.configure(text='ISO creada y verificada' if item[1]==0 else 'Construcción incompleta; conserva la carpeta y revisa el registro')
                    for widget in self.controls:widget.configure(state='readonly' if widget is self.selector else 'normal')
                else:
                    self.log.configure(state='normal');self.log.insert('end',item);self.log.see('end');self.log.configure(state='disabled')
                    match=re.search(r'ISO write: (\d+)%',item)
                    if match:self.progress.stop();self.progress.configure(mode='determinate',value=int(match[1]))
        except queue.Empty:pass
        self.root.after(100,self.pump)
    def close(self):
        if self.running:messagebox.showinfo('Construcción activa','Espera a que termine. Los registros y el checkpoint se conservan en la carpeta de trabajo.');return
        self.root.destroy()

def start(app,defaults=None):
    root=tk.Tk();Application(root,app,defaults);root.mainloop()
