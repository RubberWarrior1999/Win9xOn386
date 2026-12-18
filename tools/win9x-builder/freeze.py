"""Build a self-contained x64 Windows executable into an external directory."""
from pathlib import Path
import argparse,subprocess,sys

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();root=Path(__file__).resolve().parent;out=a.output.resolve()
    command=[sys.executable,'-m','PyInstaller','--noconfirm','--onefile','--windowed','--noupx',
             '--name','Win9xOn386','--distpath',str(out/'dist'),'--workpath',str(out/'build'),
             '--specpath',str(out),'--paths',str(root),'--collect-submodules','pycdlib']
    for name in ('profiles','patches','boot','third-party-licenses'):command+=['--add-data',str(root/name)+':'+name]
    for name in ('test_builder','test_cabinet','test_gui','test_media','test_source_identity','test_automatic','test_startup'):
        command+=['--hidden-import',name]
    command+=[str(root/'frozen_launcher.py')]
    subprocess.run(command,check=True,cwd=root)

if __name__=='__main__':main()
