"""Run the validated AC-detection generator against Me's setup VMM32."""
from pathlib import Path
OUT=Path(__file__).resolve().parent;AUDIT=OUT.parent
source=(AUDIT/'me/ac-detection-patch/build_patch.py').read_text()
source=source.replace('ROOT=OUT.parents[2]','ROOT=OUT.parents[1]')
source=source.replace("OUT/'VMM32-before.VXD'","OUT/'me/WIN_20/vmm32.vxd'")
source=source.replace("OUT/'VMM32-ac-detection.VXD'","OUT/'me/VMM32-ac-media.VXD'")
source=source.replace("OUT/'patch-build-and-tests.json'","OUT/'me/ac-media-build-and-tests.json'")
exec(compile(source,'Me setup VMM32 AC detection','exec'),{'__file__':str(Path(__file__))})
