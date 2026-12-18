from pathlib import Path
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab'
s=(P/'r3/source/win9x-r3-isos.py').read_text()
s=s.replace("O=R/'386-direct-kernel-lab/r3'","O=R/'386-direct-kernel-lab/r5'")
s=s.replace("source=R/(label+' - CPU family fallback v2.iso');dest=R/(label+' - 386 ISA R3.iso')","source=R/(label+' - 386 ISA R4.iso');dest=R/(label+' - 386 ISA R5.iso')")
s=s.replace("replacements['/CPUID386.TXT']=O/'ISA386.TXT'","replacements['/CPUID386.TXT']=O/'ISA386.TXT'\n replacements['/ISA386.TXT']=O/'ISA386.TXT'")
s=s.replace(" c.add_file(str(O/'ISA386.TXT'),iso_path='/ISA386.TXT',joliet_path='/ISA386.TXT')",'')
note='''Windows 98 FE / 98 SE / Me - experimental 386 ISA revision R5

Includes all R4 repairs unchanged outside RT.SYS, runtime VGA.DRV and notes.
Runtime VGA.DRV: 63 register-only SHL-by-one to ADD-self changes per system.
The defined result/flags match; AF is proved overwritten before observation.
No memory or VGA port operation is replaced. The MINI installer variant is
left unchanged. Intel 386 nominal timing is 3 to 2 clocks per changed operation;
no overall graphics performance measurement was made.

Four additional Me RT.SYS native-386 alternatives preserve conditions:
- publication: protected XCHG with prior node-link publication and the original
  already-published result case;
- counter: protected LOCK INC only when the original code would advance;
- drain: protected XCHG, retaining old ESI when another consumer cleared the head;
- RtCompareExchange API: keep the complete comparison, output and boolean result.

The existing CPU selector is retained. 386 takes the fallback; 486 and later
keep the original CMPXCHG paths, including a no-CPUID 486. No user-mode CLI.
Incoming IF is restored, including IF=0; there is no unconditional STI.
Whole-loop RT shortcuts require IF already clear. With IF set, the original
loop/load/branch algorithm runs with only each atomic operation protected.

70,400 RT actual-binary comparisons cover four CPU profiles, IF clear/set,
relocated images, head/node updates and output aliasing. Counter/API tests run
through function return; publication/drain stop at their original continuations.
Full registers, flags, links, output, stack and saved locals were compared.

VGA arithmetic passed 136,302 opcode input comparisons and 1,024 comparisons
of original driver carry chains. This is not a full Windows graphics test.

Protected RT paths assume one CPU, ordinary non-faulting RAM and no operand
alias into transient stack scratch. They do not prove SMP, NMI, DMA, MMIO
or fault safety.
Other RT hardware-specific instructions and checks remain. This is not a claim
that the complete real-time driver or Windows works on a 386.

Cabinet members and all earlier ISO9660/Joliet files are compared. The R4
interactive El Torito image is retained byte-for-byte, with no identity or
product key added. No new guest installation, boot or workload was tested.

ES: se conservan las reparaciones R4 y se anaden cuatro alternativas en RT.SYS
de Me y 63 simplificaciones de registros en VGA.DRV de cada sistema.
Se mantienen las condiciones del algoritmo, el resultado, las banderas e IF.
Las pruebas de RT compararon 70.400 escenarios sobre instrucciones originales.
No es una certificacion de todo el controlador ni del sistema en un 386.
'''
start=s.index("notes='''");end=s.index("(O/'ISA386.TXT').write_bytes(notes)",start)
s=s[:start]+'notes='+repr(note.replace('\n','\r\n').encode('ascii'))+'\n'+s[end:]
exec(compile(s,str(P/'r3/source/win9x-r3-isos.py'),'exec'),globals())

