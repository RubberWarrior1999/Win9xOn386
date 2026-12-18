"""Read-only execution samples from the isolated CAB test instance."""
from pathlib import Path
O=Path(__file__).resolve().parent;H=O.parents[1]
source=(H/'winme-386-audit/sample_execution70.py').read_text().replace("root=Path(__file__).resolve().parent;pid=int(sys.argv[1])","root=H/'win98se-386-audit';pid=int(sys.argv[1])").replace("out=root/'reports/install-386-v2/boot-failure/post-setup-gray-second70/execution-samples.json'","out=O/'microsoft-validation/legacy-execution-samples.json'")
exec(compile(source,'Read-only isolated CPU sample','exec'),{'__file__':str(H/'winme-386-audit/sample_execution70.py'),'H':H,'O':O})
