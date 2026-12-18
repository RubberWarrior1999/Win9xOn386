"""Synthetic runtime checks; never open an installation medium or VM."""
from pathlib import Path
import json,queue,sys,tempfile,unittest

class StandaloneTests(unittest.TestCase):
    def test_bundled_resources_and_profile_recipes(self):
        root=Path(__file__).resolve().parent.parent
        counts={}
        for key in ('98fe','98se','me'):
            profile=json.loads((root/'profiles'/(key+'.json')).read_text(encoding='utf-8'))
            self.assertFalse(profile['boot'].get('external_asset_required',False))
            if profile['boot'].get('construction'):
                boot=json.loads((root/profile['boot']['construction']).read_text(encoding='utf-8'))
                self.assertEqual(boot['output_sha256'],profile['boot']['sha256'])
                self.assertTrue(boot['inputs']);self.assertTrue(boot['files'])
            for item in profile['components']+[profile['installer']]:
                recipe=json.loads((root/item['recipe']).read_text(encoding='utf-8'))
                self.assertEqual(recipe['system'],key)
            counts[key]=len(profile['components'])
        self.assertEqual(counts,{'98fe':16,'98se':29,'me':34})

    @unittest.skipUnless(getattr(sys,'frozen',False),'Frozen worker smoke test')
    def test_frozen_gui_worker(self):
        import tkinter as tk
        from .gui import Application
        root=tk.Tk();root.withdraw()
        try:
            app=Application(root,Path(__file__).resolve().parent.parent)
            app.values['source'].set('C:/synthetic/original.iso')
            command=app.command()
            self.assertEqual(command[0],sys.executable)
            self.assertNotIn('-u',command);self.assertNotIn('python-modules',app.values)
            self.assertEqual(set(app.values),{'source'});self.assertIn('--auto',command)
            app.worker([sys.executable,'--list-profiles'])
            messages=[]
            while not app.events.empty():messages.append(app.events.get_nowait())
            self.assertEqual(messages[-1],('done',0))
            text=''.join(m for m in messages if isinstance(m,str))
            for key in ('98fe','98se','me'):self.assertIn(key,text)
            self.assertEqual(root.state(),'withdrawn')
        finally:root.destroy()
