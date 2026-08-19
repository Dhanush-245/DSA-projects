from __future__ import annotations
import os, shutil, zipfile
from pathlib import Path

class FileSystem:
    def list_dir(self, path):
        return sorted(Path(path).iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
    def create_folder(self, parent, name):
        p = Path(parent) / name; p.mkdir(exist_ok=False); return p
    def rename(self, path, name):
        return Path(path).rename(Path(path).with_name(name))
    def delete(self, path):
        p = Path(path); shutil.rmtree(p) if p.is_dir() else p.unlink()
    def copy(self, source, destination):
        src, dst = Path(source), Path(destination) / Path(source).name
        return Path(shutil.copytree(src, dst) if src.is_dir() else shutil.copy2(src, dst))
    def search(self, root, query):
        q = query.lower(); return [p for p in Path(root).rglob("*") if q in p.name.lower()]
    def details(self, path):
        p=Path(path); s=p.stat()
        return {"name":p.name,"path":str(p.resolve()),"type":"folder" if p.is_dir() else p.suffix or "file","size":s.st_size,"modified":s.st_mtime}
    def compress(self, paths, output):
        with zipfile.ZipFile(output,"w",zipfile.ZIP_DEFLATED) as z:
            for raw in paths:
                p=Path(raw)
                if p.is_dir():
                    for f in p.rglob("*"):
                        if f.is_file(): z.write(f, f.relative_to(p.parent))
                else: z.write(p,p.name)
        return Path(output)
    def open(self, path):
        p=str(Path(path).resolve())
        if os.name=="nt": os.startfile(p)
        else:
            import subprocess, sys
            subprocess.Popen(["open" if sys.platform=="darwin" else "xdg-open",p])
