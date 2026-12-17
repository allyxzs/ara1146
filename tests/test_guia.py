import json,os,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from guia_bucal.core import guide,demo,grafico,TOPICS
from guia_bucal.web import I18N,PAGE
class Core(unittest.TestCase):
    def test_ten_topics_trilingual(self):
        self.assertEqual(len(TOPICS),10)
        for k,v in TOPICS.items():
            for l in ("en","pt","es"):
                self.assertTrue(v[l]["title"] and v[l]["plain"] and len(v[l]["steps"])>=3,(k,l))
    def test_guide_pt(self):
        d=guide("bleeding_gums","pt"); self.assertEqual(d["title"],"Gengiva que sangra"); self.assertEqual(d["urgency"],2)
    def test_tooth_pain_urgent(self): self.assertEqual(guide("tooth_pain","es")["urgency"],3)
    def test_red_flag_raises_urgency(self):
        self.assertEqual(guide("sensitivity","en",concerns=["swelling"])["urgency"],3)
    def test_unknown_topic(self):
        with self.assertRaises(ValueError): guide("nope")
    def test_demo_and_grafico(self):
        self.assertEqual(demo()["summary"]["stat1"],10); self.assertIn("<svg",grafico())
class I18n(unittest.TestCase):
    def test_key_parity(self):
        en=set(I18N["en"]); self.assertEqual(set(I18N["pt"]),en); self.assertEqual(set(I18N["es"]),en)
        for l in I18N:
            for k,v in I18N[l].items(): self.assertTrue(v,(l,k))
    def test_page_selector(self):
        for s in ('data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage",'lang="en"'):
            self.assertIn(s,PAGE)
    def test_readmes(self):
        root=os.path.join(os.path.dirname(__file__),"..")
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            self.assertTrue(os.path.exists(os.path.join(root,f)),f)
        en=open(os.path.join(root,"README.md"),encoding="utf-8").read()
        self.assertIn("README.pt-BR.md",en); self.assertIn("README.es.md",en); self.assertIn("assets/demo.gif",en)
if __name__=="__main__": unittest.main()
