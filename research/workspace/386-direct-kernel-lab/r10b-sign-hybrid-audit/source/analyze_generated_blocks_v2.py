from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/analyze_generated_blocks.py').read_text().replace("F/'generated-prototypes'","F/'generated-prototypes-v2'").replace("F/'generated-block-analysis.json'","F/'generated-block-analysis-v2.json'")
exec(compile(s,'generated-block-analysis-v2','exec'),dict(__file__=__file__,__name__='__main__'))
