import json, os, sys, unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from world_cup_notebook.core import compute, demo_input, grafico_svg
from world_cup_notebook.server import handle
from world_cup_notebook.web import I18N, PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_demo_values(self):
        d=compute(demo_input()); self.assertEqual(d["goals_per_match"],2.69); self.assertEqual(d["goals_per_team"],5.38); self.assertEqual(d["matches_per_team"],4.0); self.assertEqual(d["minutes_per_goal"],33.5); self.assertEqual(d["years_since"],4)
    def test_validation(self):
        with self.assertRaises(ValueError): compute({"year":1800,"goals":10,"matches":5,"teams":8})
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(),grafico_svg())
        with open(os.path.join(ROOT,"assets","grafico.svg"),encoding="utf-8") as f:
            self.assertEqual(f.read(),grafico_svg())
class Web(unittest.TestCase):
    def test_i18n_same_keys(self):
        self.assertEqual(set(I18N["en"]),set(I18N["pt"])); self.assertEqual(set(I18N["en"]),set(I18N["es"]))
    def test_page_selector_localstorage(self):
        for token in ('data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage","ara1786-lang"):
            self.assertIn(token,PAGE)
    def test_health_and_demo(self):
        code,_,body=handle("GET","/api/health"); self.assertEqual(code,200)
        self.assertEqual(json.loads(body),{"ok":True,"agente":"ara1786","porta":17860})
        code,_,body=handle("GET","/api/demo"); self.assertEqual(code,200)
        self.assertEqual(json.loads(body),compute(demo_input()))
    def test_post_and_404(self):
        code,_,_=handle("POST","/api/notebook",json.dumps(demo_input()).encode()); self.assertEqual(code,200)
        self.assertEqual(handle("GET","/nope")[0],404)
    def test_readmes_link_each_other(self):
        for name in ("README.md","README.pt-BR.md","README.es.md"):
            with open(os.path.join(ROOT,name),encoding="utf-8") as f: text=f.read()
            for other in ("README.md","README.pt-BR.md","README.es.md"): self.assertIn(other,text)
if __name__=="__main__": unittest.main()
