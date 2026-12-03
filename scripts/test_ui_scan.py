import unittest, tempfile
from pathlib import Path
from ui_scan import scan
class ScanTests(unittest.TestCase):
    def test_hints_and_exclusions(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/'a.tsx').write_text('<Card>歡迎回來 👋</Card>\nconst s={padding:13};\n',encoding='utf8')
            (p/'node_modules').mkdir(); (p/'node_modules'/'x.tsx').write_text('<Card/>')
            hits=scan(p)
            self.assertEqual({x['rule'] for x in hits},{'U01','U03','U04','U05'})
            self.assertTrue(all(x['file']=='a.tsx' for x in hits))
    def test_clean(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.tsx'; p.write_text('<Text>設定</Text>')
            self.assertEqual(scan(p),[])
if __name__=='__main__': unittest.main()
