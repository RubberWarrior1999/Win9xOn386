from pathlib import Path
R=Path(__file__).resolve().parent
source=(R.parent/'winme-386-audit/sample_execution70.py').read_text().replace("root/'reports/install-386-v2/boot-failure/post-setup-gray-second70/execution-samples.json'","root/'reports/se-runtime-media/extractor-execution-samples.json'")
exec(compile(source,'Read-only isolated SE extractor CPU samples','exec'),{'__file__':__file__})
