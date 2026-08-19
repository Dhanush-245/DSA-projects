import tempfile, unittest
from pathlib import Path
from filesystem import FileSystem

class FileSystemTests(unittest.TestCase):
    def test_operations(self):
        with tempfile.TemporaryDirectory() as d:
            fs=FileSystem(); root=Path(d); folder=fs.create_folder(root,"docs")
            (folder/"note.txt").write_text("hello")
            self.assertEqual(fs.search(root,"note"),[folder/"note.txt"])
            fs.copy(folder/"note.txt",root); self.assertTrue((root/"note.txt").exists())
            fs.rename(root/"note.txt","renamed.txt"); self.assertTrue((root/"renamed.txt").exists())
            fs.compress([folder],root/"out.zip"); self.assertTrue((root/"out.zip").exists())

if __name__=="__main__": unittest.main()
