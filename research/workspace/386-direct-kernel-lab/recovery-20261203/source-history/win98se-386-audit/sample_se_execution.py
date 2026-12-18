"""Read-only CPU samples; exact existing 7.0 archive determines state layout."""
from pathlib import Path
import sys
R=Path(__file__).resolve().parent
source=(R.parent/'winme-386-audit/sample_execution70.py').read_text()
source=source.replace("root/'reports/install-386-v2/boot-failure/post-setup-gray-second70/execution-samples.json'","root/'reports/se-automatic-v1/execution-samples.json'")
exec(compile(source,'SE read-only execution samples','exec'),{'__file__':__file__})
