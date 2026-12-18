from pathlib import Path
import shutil
O=Path(__file__).resolve().parent.parent
old=O/'graphics-template-inventory.json';backup=O/'graphics-template-inventory-v1.json'
if old.exists() and not backup.exists():shutil.copy2(old,backup)
from graphics_template_inventory import main
main()
