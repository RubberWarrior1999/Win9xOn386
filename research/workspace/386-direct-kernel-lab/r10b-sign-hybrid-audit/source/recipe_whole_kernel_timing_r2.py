from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/recipe_whole_kernel_timing.py').read_text().replace('recipe-superopt/whole-kernel-timing','recipe-superopt/whole-kernel-timing-r2')
exec(compile(s,'full-per-variant-kernel-validation','exec'),dict(__file__=__file__,__name__='__main__'))
