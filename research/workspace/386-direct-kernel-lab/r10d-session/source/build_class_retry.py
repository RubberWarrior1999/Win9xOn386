"""Retry the original native class installer after the driver key was created.

No signing policy, ConfigFlags, PTE or Windows executable is edited by this tool.
"""
from resources import O,P
import sys
sys.path.insert(0,str(P/'r10b-sign-hybrid-audit/source'))
s=(O/'source/generated_driver_builder.py').read_text()
s=s.replace('guest-expanded-driver','guest-class-retry').replace(r'C:\R10D.DRV',r'C:\R10DC.DRV').replace(r'C:\R10D.CS8',r'C:\R10DC.CS8').replace(r'C:\R10DINST.LOG',r'C:\R10DCLAS.LOG')
dest=O/'source/generated_class_retry.py';dest.write_text(s)
exec(compile(s,str(dest),'exec'),{'__name__':'__main__','__file__':str(dest)})
