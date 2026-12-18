from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/analyze_generated_blocks.py').read_text().replace("F/'generated-prototypes'","F/'generated-prototypes-v3'").replace("F/'generated-block-analysis.json'","F/'generated-block-analysis-v3.json'")
exec(compile(s,'generated-block-analysis-v3-undefined-flag-audit','exec'),dict(__file__=__file__,__name__='__main__'))
