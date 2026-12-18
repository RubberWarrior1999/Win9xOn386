import sys
from build_iso import main
if '--gui' not in sys.argv:sys.argv.append('--gui')
raise SystemExit(main())
