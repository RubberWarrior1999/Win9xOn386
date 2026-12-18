"""Extend the existing safe service boundary for the second certified data floppy."""
import __main__ as main
from pathlib import Path
assert main.tag == 'me-apps-7'
assert main.uid.hex() == '90988392aad08eb76fcced52ee7b17a3'
source = (main.E/'integration-round2/source/native_health_media_service.py').read_text()
source = source.replace('_service_before_health_media', '_service_before_memory_media')
source = source.replace('_health_media_service', '_memory_media_service')
source = source.replace('native-health-media', 'native-memory-media')
source = source.replace('native-health-floppy-preparation', 'native-memory-floppy-preparation')
source = source.replace('guest-native-health-r1', 'guest-native-memory-r2')
source = source.replace('native_health_media_service.py', 'native_memory_media_service.py')
exec(compile(source, 'Me7-certified-native-memory-data-floppy-service', 'exec'),
     main.__dict__)
