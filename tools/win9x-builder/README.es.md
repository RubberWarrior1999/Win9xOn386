# Win9xOn386

Aplicación Windows para preparar fuera de línea medios de instalación de Windows 98 FE, Windows 98 SE y Windows Me con los perfiles de compatibilidad con el 386 del proyecto.

[English](README.md)

La ventana y la línea de comandos utilizan el mismo motor. En el EXE portátil elige únicamente la ISO original y pulsa Crear ISO parcheada. El sistema se identifica por tamaño y hash; se generan nombres nuevos de trabajo y salida junto al original, sin sobrescribir archivos existentes. Las recetas del parche y de arranque están integradas. No necesitas elegir un paquete ni un disquete aparte. El original se abre exclusivamente para lectura.

## Requisitos

- EXE portátil: Windows 10/11 x64, con Python incluido. Para ejecutar el código fuente se requiere Python 3.12 o superior y Tkinter.
- `pycdlib==1.22.0`. Puedes instalarlo con `python -m pip install -r requirements.txt` o indicar una carpeta existente mediante `--python-modules`.
- Tu ISO original inglesa exacta. Las identidades SHA-256 admitidas están en `profiles/*.json` y se muestran con `--list-profiles`. Cada ejecución registra el SHA-256 observado del original; cada componente modificado también exige su SHA-256 exacto. Otras ediciones o idiomas se rechazan.
- El arranque se prepara automáticamente: FE/SE conservan el disquete de su ISO original verificada; Me reconstruye FAT12 con los archivos nativos de Emergency Boot Disk de BASE2.CAB y la plantilla de sector de arranque de FORMAT.COM. Los binarios DOS y el código de arranque se extraen de tu ISO; no se distribuyen dentro de la aplicación.
- Espacio para las carpetas CAB afectadas, sus verificaciones y la ISO nueva. La reserva predeterminada es de 10 GiB y el presupuesto de trabajo, de 8 GiB.

La extracción utiliza `Cabinet.dll` del propio anfitrión. La compresión MSZIP y el masterizado se realizan en Python. El constructor no necesita 7-Zip, herramientas WIM, permisos de administrador ni descargas automáticas.

## Uso

Abre el EXE de la release. Para ejecutarlo desde código fuente, abre `Abrir-Win9xOn386.cmd` o ejecuta:

```sh
python build_iso.py --gui
```

Por línea de comandos:

```sh
python build_iso.py --profile 98se --source original.iso --work trabajo-nuevo --output actual.iso
python build_iso.py --profile me --source original-me.iso --work trabajo-me-nuevo --output actual-me.iso
```

La carpeta de trabajo y la salida deben ser nuevas e independientes del original. Sus identidades se comprueban antes de crear el workspace. Ante un fallo se conservan registros, candidatos y estado; utiliza otra carpeta para repetir una etapa de componentes o CAB.

Después de verificar todos los componentes y carpetas CAB, `MASTER-INPUTS.json` certifica las entradas del masterizado. Si sólo necesitas repetir esa etapa:

```sh
python build_iso.py --resume-master trabajo-nuevo --output otra-actual.iso
```

La reanudación vuelve a verificar esas identidades y no repite los cambios de componentes ni CAB. Una salida incompleta `.partial` se conserva para diagnóstico y nunca se sobrescribe silenciosamente.

## Modo automático con una sola entrada

```sh
python build_iso.py --auto --source original.iso
```

La interfaz gráfica utiliza este modo. La salida se crea junto al original con el sufijo `-Win9xOn386.iso`; se evitan nombres de ISO, registros y carpetas de trabajo ya existentes. Usa una carpeta donde puedas escribir. Los hashes originales y de cada componente siguen siendo obligatorios. FE/SE conservan su arranque original; Me usa su núcleo EBD (`winboot.ebd`), intérprete y controlador ATAPI. El núcleo EBD ya incluye XMS, por lo que no se carga HIMEM por duplicado. No se impone nombre, organización ni clave.

## Qué se comprueba

Se aplican las recetas actuales y los instaladores con selección de CPU. Se conservan el fallback del 386 y las rutas nativas del 486 y superiores. No se incorpora ninguna clave, nombre de usuario u organización: Setup sigue siendo interactivo.

Se reconstruyen las carpetas lógicas CAB completas afectadas. Se preservan nombres, fechas, atributos, índices de carpeta y enlaces de continuación. La extracción nativa FDI comprueba todos sus miembros, incluidos los que no cambian; sólo se acepta una distribución cuyos bytes coincidan íntegramente.

La ISO conserva las rutas ISO9660 y los alias Joliet originales. Los archivos sin cambios se leen directamente del original, evitando otra extracción completa del CD. Antes de finalizar se verifican todos los contenidos y rutas, el disquete y el catálogo El Torito. Se guardan hashes, registros por etapa e informes.

Las ISO completas de FE, SE y Me pasaron la lectura y verificación de todos sus archivos. FDI verificó 16/29/34 componentes modificados y 1191/719/1503 miembros de carpetas, respectivamente. El medio FE admitido es `en_windows_98_first_edition_x86_dvd.iso`, de 654219264 bytes y SHA-256 fijado en su perfil. FE se construyó por etapas reutilizando los CAB ya verificados, después de comprobar que cada CAB original coincidía exactamente por SHA-256; no se completó una nueva ejecución FE de Builder en una sola pasada. SE y Me sí pasaron construcciones en una sola ejecución. La aplicación no descargó medios adicionales.

Los medios son experimentales. Construir y verificar los CAB en el anfitrión y el catálogo de arranque no equivale a validar el arranque invitado, una instalación limpia, hardware físico ni estabilidad prolongada. `STATUS.json` recoge las pruebas efectivamente realizadas. La aplicación no reemplaza las ISO de referencia ni los discos instalados.

Las contribuciones originales utilizan [MIT](LICENSE). Véanse [créditos y dependencias](CREDITS.md). El paquete de código no contiene ISO, CAB, ejecutables de Windows, disquetes de inicio, claves, discos virtuales ni ROM de emuladores.

La comprobación inicial de componentes se conserva como evidencia adicional; después se validó la lectura del disco completo con el medio recién proporcionado.

La versión 1.1 integra la detección por una sola ISO y la preparación del arranque. Las pruebas exactas y su diferencia respecto de las imágenes anteriores están en [INTEGRATED-VALIDATION.json](INTEGRATED-VALIDATION.json). Me usa el núcleo de Emergency Boot Disk, no el del sistema instalado; el arranque final se reconstruyó del original y se masterizó reutilizando CAB idénticos certificados por FDI. No se afirma una nueva instalación limpia.
