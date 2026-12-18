from pathlib import Path
import sys,unittest

@unittest.skipUnless(sys.platform=='win32','Windows Tk hidden control')
class GUITests(unittest.TestCase):
    def test_hidden_one_input_command_and_log(self):
        import tkinter as tk
        from win9x.gui import Application
        root=tk.Tk();root.withdraw()
        try:
            app=Application(root,Path(__file__).resolve().parent,dict(reserve_gib=33,max_new_gib=8))
            self.assertEqual(set(app.values),{'source'})
            with self.assertRaises(ValueError):app.command()
            app.values['source'].set('C:/synthetic/original.iso');command=app.command()
            self.assertIn('--auto',command);self.assertEqual(command[command.index('--source')+1],'C:/synthetic/original.iso')
            for flag in ('--profile','--boot-image','--work','--output','--python-modules'):self.assertNotIn(flag,command)
            self.assertEqual(command[command.index('--reserve-gib')+1],'33')
            self.assertIn('Win9xOn386',app.destination.cget('text'))
            app.events.put('synthetic progress\n');app.pump();root.update_idletasks();self.assertIn('synthetic progress',app.log.get('1.0','end'));self.assertEqual(root.state(),'withdrawn');self.assertEqual(root.title(),'Win9xOn386')
            app.events.put(('done',0));app.pump();self.assertEqual(app.status.cget('text'),'ISO creada y verificada')
        finally:root.destroy()

if __name__=='__main__':unittest.main(verbosity=2)
