# Win9xOn386

Aplicación Windows para preparar fuera de línea medios de instalación de Windows 98 FE, Windows 98 SE y Windows Me con los perfiles de compatibilidad con el 386 del proyecto.

[English](README.md)

La ventana y la línea de comandos utilizan el mismo motor. Selecciona la ISO original compatible, una carpeta de trabajo nueva y una ISO de salida nueva. FE y Me requieren además tu imagen de disquete de inicio compatible. El original se abre exclusivamente para lectura. La aplicación no monta sistemas instalados, modifica el registro del anfitrión ni ejecuta los componentes de Windows incluidos en los medios.

## Requisitos

- Windows anfitrión con Python 3.12 o superior y Tkinter.
- `pycdlib==1.22.0`. Puedes instalarlo con `python -m pip install -r requirements.txt` o indicar una carpeta existente mediante `--python-modules`.
- Tu ISO original inglesa exacta. Las identidades SHA-256 admitidas están en `profiles/*.json` y se muestran con `--list-profiles`. Cada ejecución registra el SHA-256 observado del original; cada componente modificado también exige su SHA-256 exacto. Otras ediciones o idiomas se rechazan.
- Para FE y Me, el disquete compatible de 1,44 MB cuyo hash coincide con el perfil. Son los disquetes interactivos conservados en sus medios R6e. Extrae el disquete El Torito de tu propia ISO retenida o utiliza el archivo local correspondiente. No se acepta un disquete DOS arbitrario. La ISO Me Retail utilizada no incluye arranque. Esa imagen de Windows se proporciona por separado y queda fuera del paquete de código.
- Espacio para las carpetas CAB afectadas, sus verificaciones y la ISO nueva. La reserva predeterminada es de 10 GiB y el presupuesto de trabajo, de 8 GiB.

La extracción utiliza `Cabinet.dll` del propio anfitrión. La compresión MSZIP y el masterizado se realizan en Python. El constructor no necesita 7-Zip, herramientas WIM, permisos de administrador ni descargas automáticas.

## Uso

Abre `Abrir-Win9xOn386.cmd` o ejecuta:

```sh
python build_iso.py --gui
```

Por línea de comandos:

```sh
python build_iso.py --profile 98se --source original.iso --work trabajo-nuevo --output actual.iso
python build_iso.py --profile me --source original-me.iso --boot-image inicio.img --work trabajo-me-nuevo --output actual-me.iso
```

La carpeta de trabajo y la salida deben ser nuevas e independientes del original. Sus identidades se comprueban antes de crear el workspace. Ante un fallo se conservan registros, candidatos y estado; utiliza otra carpeta para repetir una etapa de componentes o CAB.

Después de verificar todos los componentes y carpetas CAB, `MASTER-INPUTS.json` certifica las entradas del masterizado. Si sólo necesitas repetir esa etapa:

```sh
python build_iso.py --resume-master trabajo-nuevo --output otra-actual.iso
```

La reanudación vuelve a verificar esas identidades y no repite los cambios de componentes ni CAB. Una salida incompleta `.partial` se conserva para diagnóstico y nunca se sobrescribe silenciosamente.

## Recuperar el disquete retenido

Si conservas tu ISO R6e, puedes extraer su disquete interactivo exacto sin modificar esa ISO:

```sh
python build_iso.py --profile me --extract-startup me-r6e-retenida.iso --output inicio-me.img
python build_iso.py --profile 98fe --extract-startup fe-r6e-retenida.iso --output inicio-fe.img
```

El comando exige una salida nueva y verifica parámetros de arranque, tamaño y SHA-256 del perfil antes de escribir. No convierte un disquete arbitrario en uno compatible. La ISO Me Retail original no contiene un disquete que pueda extraerse. El paquete de código necesita ese archivo de Windows proporcionado por separado.

## Qué se comprueba

Se aplican las recetas actuales y los instaladores con selección de CPU. Se conservan el fallback del 386 y las rutas nativas del 486 y superiores. No se incorpora ninguna clave, nombre de usuario u organización: Setup sigue siendo interactivo.

Se reconstruyen las carpetas lógicas CAB completas afectadas. Se preservan nombres, fechas, atributos, índices de carpeta y enlaces de continuación. La extracción nativa FDI comprueba todos sus miembros, incluidos los que no cambian; sólo se acepta una distribución cuyos bytes coincidan íntegramente.

La ISO conserva las rutas ISO9660 y los alias Joliet originales. Los archivos sin cambios se leen directamente del original, evitando otra extracción completa del CD. Antes de finalizar se verifican todos los contenidos y rutas, el disquete y el catálogo El Torito. Se guardan hashes, registros por etapa e informes.

Las ISO completas de FE, SE y Me pasaron la lectura y verificación de todos sus archivos. FDI verificó 16/29/34 componentes modificados y 1191/719/1503 miembros de carpetas, respectivamente. El medio FE admitido es `en_windows_98_first_edition_x86_dvd.iso`, de 654219264 bytes y SHA-256 fijado en su perfil. FE se construyó por etapas reutilizando los CAB ya verificados, después de comprobar que cada CAB original coincidía exactamente por SHA-256; no se completó una nueva ejecución FE de Builder en una sola pasada. SE y Me sí pasaron construcciones en una sola ejecución. La aplicación no descargó medios adicionales.

Los medios son experimentales. Construir y verificar los CAB en el anfitrión y el catálogo de arranque no equivale a validar el arranque invitado, una instalación limpia, hardware físico ni estabilidad prolongada. `STATUS.json` recoge las pruebas efectivamente realizadas. La aplicación no reemplaza las ISO de referencia ni los discos instalados.

Las contribuciones originales utilizan [MIT](LICENSE). Véanse [créditos y dependencias](CREDITS.md). El paquete de código no contiene ISO, CAB, ejecutables de Windows, disquetes de inicio, claves, discos virtuales ni ROM de emuladores.

La comprobación inicial de componentes se conserva como evidencia adicional; después se validó la lectura del disco completo con el medio recién proporcionado.
