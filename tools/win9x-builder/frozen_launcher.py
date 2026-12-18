"""Portable Windows entry point; double-click opens the GUI."""
from pathlib import Path
import json,sys,traceback

def self_test(report):
    import contextlib,io,unittest
    import test_builder,test_cabinet,test_gui,test_media,test_source_identity,test_automatic,test_startup
    from win9x.standalone_check import StandaloneTests
    import pycdlib
    output=io.StringIO();suite=unittest.TestSuite()
    for module in (test_builder,test_cabinet,test_gui,test_media,test_source_identity,test_automatic,test_startup):
        suite.addTests(unittest.defaultTestLoader.loadTestsFromModule(module))
    suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(StandaloneTests))
    with contextlib.redirect_stdout(output),contextlib.redirect_stderr(output):
        result=unittest.TextTestRunner(stream=output,verbosity=2).run(suite)
    value=dict(success=result.wasSuccessful() and not result.skipped,tests=result.testsRun,
               failures=len(result.failures),errors=len(result.errors),skipped=len(result.skipped),
               frozen=bool(getattr(sys,'frozen',False)),python=sys.version,
               executable=sys.executable,bundle=str(getattr(sys,'_MEIPASS','')),
               log=output.getvalue())
    report.write_text(json.dumps(value,indent=2),encoding='utf-8')
    return 0 if value['success'] else 1

def run():
    if len(sys.argv)==3 and sys.argv[1]=='--self-test-report':return self_test(Path(sys.argv[2]))
    if len(sys.argv)==1:sys.argv.append('--gui')
    from build_iso import main
    try:return main()
    except Exception:
        text=traceback.format_exc()
        if sys.stderr is not None:sys.stderr.write(text)
        if '--worker-log' not in sys.argv and '--gui' in sys.argv:
            from tkinter import messagebox
            messagebox.showerror('Win9xOn386',text)
        return 1

if __name__=='__main__':raise SystemExit(run())
