from pathlib import Path
TMP=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab'
s=(P/'r3/source/win9x-r3-isos.py').read_text()
s=s.replace("O=R/'386-direct-kernel-lab/r3'","O=R/'386-direct-kernel-lab/r4'")
s=s.replace('experimental 386 ISA revision R3','experimental 386 ISA revision R4')
s=s.replace("source=R/(label+' - CPU family fallback v2.iso');dest=R/(label+' - 386 ISA R3.iso')","source=R/(label+' - 386 ISA R3.iso');dest=R/(label+' - 386 ISA R4.iso')")
s=s.replace("replacements['/CPUID386.TXT']=O/'ISA386.TXT'","replacements['/CPUID386.TXT']=O/'ISA386.TXT'\n replacements['/ISA386.TXT']=O/'ISA386.TXT'")
s=s.replace(" c.add_file(str(O/'ISA386.TXT'),iso_path='/ISA386.TXT',joliet_path='/ISA386.TXT')",'')
s=s.replace('Includes the previous v2 repairs, R1/R2 changes and the validated R3 additions:', '''R4 adds thirteen kernel CAS-call loop alternatives across five binaries:
ACPI OR in FE/SE/Me; Me KS six SUB and two ADD; Me NIC1394 OR and AND.
The 386 alternatives use native LOCK operations while protected against
maskable interrupts, reconstruct full old/new register results and successful
comparison flags, and restore incoming IF. 486 and later keep original code.
106,496 actual-loop comparisons cover four CPU profiles, both IF states,
alignment, RAM interference and relocated image loading. No guest boot tested.
Assumptions: one CPU, ordinary non-faulting RAM, no operand alias into transient
stack scratch. No proof of SMP/NMI/MMIO or page-fault safety is claimed.

Includes the previous v2 repairs, R1/R2 changes and the validated R3 additions:''')
s=s.replace('The ISO starts from the previous v2 image.','The ISO starts from the complete previous R3 image.')
s=s.replace('Se conservan todas las reparaciones de v2.','Se conservan todas las reparaciones anteriores y se anaden trece alternativas\nde bucles CAS en controladores, probadas con 106.496 comparaciones.')
exec(compile(s,str(P/'r3/source/win9x-r3-isos.py'),'exec'),globals())

