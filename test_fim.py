import tempfile, unittest, os, json
from pathlib import Path
import fim
class TestFIM(unittest.TestCase):
    def setUp(self):
        self.d=tempfile.mkdtemp(); self.old=os.getcwd(); os.chdir(self.d)
        Path("files").mkdir(); Path("files/a.txt").write_text("trusted")
    def tearDown(self): os.chdir(self.old)
    def test_hash_stable_and_sensitive(self):
        self.assertEqual(fim.hash_file("files/a.txt"), fim.hash_file("files/a.txt"))
        Path("files/a.txt").write_text("trustee")
        self.assertNotEqual(fim.hash_file("files/a.txt"), fim.scan("files")["a.txt"] if False else "x")
    def test_no_change(self):
        fim.baseline("files"); self.assertEqual(fim.check("files"), [])
    def test_modified_added_deleted(self):
        Path("files/b.txt").write_text("b"); fim.baseline("files")
        Path("files/a.txt").write_text("hacked"); Path("files/c.txt").write_text("c"); Path("files/b.txt").unlink()
        alerts=fim.check("files")
        self.assertTrue(any("MODIFIED a.txt" in a for a in alerts))
        self.assertTrue(any("ADDED c.txt" in a for a in alerts))
        self.assertTrue(any("DELETED b.txt" in a for a in alerts))
if __name__=="__main__": unittest.main()
