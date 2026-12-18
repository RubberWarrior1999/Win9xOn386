from pathlib import Path
import sys,unittest

@unittest.skipUnless(sys.platform=='win32','Windows Tk hidden control')
class GUITests(unittest.TestCase):
    def test_hidden_profiles_commands_and_log(self):
        import tkinter as tk
        from win9x.gui import Application
        root=tk.Tk();root.withdraw()
        try:
            app=Application(root,Path(__file__).resolve().parent,dict(reserve_gib=33,max_new_gib=8))
            for key in ['source','work','output']:app.values[key].set('C:/synthetic/'+key)
            for name,(key,profile) in app.profiles.items():
                app.profile.set(name);app.values['boot-image'].set('C:/synthetic/startup.img');app.selected();command=app.command();self.assertEqual(command[command.index('--profile')+1],key)
                self.assertEqual('--boot-image' in command,bool(profile['boot'].get('external_asset_required')))
                self.assertEqual(command[command.index('--reserve-gib')+1],'33')
            app.events.put('synthetic progress\n');app.pump();root.update_idletasks();self.assertIn('synthetic progress',app.log.get('1.0','end'));self.assertEqual(root.state(),'withdrawn');self.assertEqual(root.title(),'Win9xOn386')
        finally:root.destroy()

if __name__=='__main__':unittest.main(verbosity=2)
