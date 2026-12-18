"""One-input GUI; recipes, profile selection and build paths are automatic."""
from pathlib import Path
import json,os,queue,re,subprocess,sys,tempfile,threading,time,tkinter as tk
from tkinter import ttk,filedialog,messagebox
from .automatic import plan_paths

class Application:
    def __init__(self,root,app,defaults=None):
        self.root=root;self.app=Path(app);self.defaults=defaults or {};self.running=False;self.events=queue.Queue()
        root.title('Win9xOn386');root.geometry('900x610');root.minsize(760,520)
        frame=ttk.Frame(root,padding=16);frame.pack(fill='both',expand=True);frame.columnconfigure(1,weight=1);frame.rowconfigure(7,weight=1)
        ttk.Label(frame,text='Win9xOn386',font=('Segoe UI',20,'bold')).grid(row=0,column=0,columnspan=3,sticky='w')
        ttk.Label(frame,text='Windows 98 FE · Windows 98 SE · Windows Me').grid(row=1,column=0,columnspan=3,sticky='w',pady=(0,12))
        self.values={'source':tk.StringVar(value=str(self.defaults.get('source') or ''))}
        ttk.Label(frame,text='ISO original').grid(row=2,column=0,sticky='w')
        entry=ttk.Entry(frame,textvariable=self.values['source']);entry.grid(row=2,column=1,sticky='ew',padx=8)
        choose=ttk.Button(frame,text='Elegir…',command=self.browse);choose.grid(row=2,column=2)
        self.controls=[entry,choose]
        self.destination=ttk.Label(frame,text='',wraplength=850);self.destination.grid(row=3,column=0,columnspan=3,sticky='w',pady=10)
        self.note=ttk.Label(frame,text='El parche está integrado. Se identifica y verifica la ISO, se prepara su arranque y se crea una ISO nueva junto al original. El original se conserva.',wraplength=850)
        self.note.grid(row=4,column=0,columnspan=3,sticky='w')
        ttk.Label(frame,text='Perfiles experimentales para 386; se conservan las rutas nativas del 486 o superior.',wraplength=850).grid(row=5,column=0,columnspan=3,sticky='w',pady=8)
        self.progress=ttk.Progressbar(frame,mode='indeterminate');self.progress.grid(row=6,column=0,columnspan=3,sticky='ew',pady=(0,8))
        self.log=tk.Text(frame,height=15,wrap='word',state='disabled');self.log.grid(row=7,column=0,columnspan=3,sticky='nsew')
        self.button=ttk.Button(frame,text='Crear ISO parcheada',command=self.build);self.button.grid(row=8,column=2,sticky='e',pady=(12,0))
        self.status=ttk.Label(frame,text='Elige la ISO original');self.status.grid(row=8,column=0,columnspan=2,sticky='w')
        self.values['source'].trace_add('write',lambda *args:self.preview());self.preview()
        root.protocol('WM_DELETE_WINDOW',self.close);root.after(100,self.pump)

    def preview(self):
        source=self.values['source'].get().strip()
        if not source:self.destination.configure(text='Salida automática en la carpeta de la ISO.');return
        try:
            work,output=plan_paths(source);self.destination.configure(text='Salida: '+str(output)+'\nTrabajo y registros: '+str(work))
        except (ValueError,OSError) as error:self.destination.configure(text=str(error))
    def browse(self):
        path=filedialog.askopenfilename(filetypes=[('Imágenes ISO','*.iso'),('Todos los archivos','*.*')])
        if path:self.values['source'].set(path)
    def command(self):
        source=self.values['source'].get().strip()
        if not source:raise ValueError('Elige la ISO original.')
        command=[sys.executable] if getattr(sys,'frozen',False) else [sys.executable,'-u','-X','utf8',str(self.app/'build_iso.py')]
        return command+['--auto','--source',source,'--reserve-gib',str(self.defaults.get('reserve_gib',10)),'--max-new-gib',str(self.defaults.get('max_new_gib',8))]
    def build(self):
        if self.running:return
        try:command=self.command()
        except ValueError as e:messagebox.showerror('Faltan datos',str(e));return
        self.running=True;self.button.configure(state='disabled');self.status.configure(text='Identificando, creando y verificando…');self.progress.configure(mode='indeterminate');self.progress.start(12)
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
                    for widget in self.controls:widget.configure(state='normal')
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
