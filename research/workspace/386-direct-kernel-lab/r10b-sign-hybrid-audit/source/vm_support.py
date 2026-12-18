from lab import P,BASE,O
import importlib.util
spec=importlib.util.spec_from_file_location('r10_readonly_vm',BASE/'source/vm_support.py');v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
vm_module=v.vm_module;memory=v.memory;fat_class=v.fat_class
