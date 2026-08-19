from __future__ import annotations
import json, tkinter as tk
from datetime import datetime
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog, ttk
from filesystem import FileSystem

class FileExplorerApp:
    def __init__(self):
        self.root=tk.Tk(); self.root.title("NovaExplorer"); self.root.geometry("1000x650")
        self.fs=FileSystem(); self.current=Path.home(); self.clipboard=None
        self.config=Path.home()/".novaexplorer.json"; self.state=self._load_state()
        self._build(); self.navigate(self.current)
    def _load_state(self):
        try: return json.loads(self.config.read_text())
        except Exception: return {"bookmarks":[],"recent":[]}
    def _save(self):
        try: self.config.write_text(json.dumps(self.state,indent=2))
        except OSError: pass
    def _build(self):
        bar=ttk.Frame(self.root); bar.pack(fill="x")
        for text,cmd in [("⌂",lambda:self.navigate(Path.home())),("↑",self.up),("New Folder",self.new_folder),("Copy",self.copy),("Paste",self.paste),("Delete",self.delete),("Rename",self.rename),("Bookmark",self.bookmark),("Zip",self.compress),("Dark",self.toggle_dark)]: ttk.Button(bar,text=text,command=cmd).pack(side="left",pad=2)
        self.path=tk.StringVar(); e=ttk.Entry(bar,textvariable=self.path); e.pack(side="left",fill="x",expand=True,padx=5); e.bind("<Return>",lambda _:self.navigate(self.path.get()))
        self.query=tk.StringVar(); se=ttk.Entry(bar,textvariable=self.query,width=18); se.pack(side="left"); se.bind("<Return>",lambda _:self.search())
        ttk.Button(bar,text="Search",command=self.search).pack(side="left")
        pane=ttk.Panedwindow(self.root,orient="horizontal"); pane.pack(fill="both",expand=True)
        side=ttk.Frame(pane); pane.add(side,weight=1); ttk.Label(side,text="Bookmarks / Recent").pack()
        self.places=tk.Listbox(side); self.places.pack(fill="both",expand=True); self.places.bind("<Double-1>",self.open_place)
        main=ttk.Frame(pane); pane.add(main,weight=5)
        self.tree=ttk.Treeview(main,columns=("type","size","modified"),show="tree headings")
        self.tree.heading("#0",text="Name"); self.tree.heading("type",text="Type"); self.tree.heading("size",text="Size"); self.tree.heading("modified",text="Modified")
        self.tree.column("#0",width=390); self.tree.pack(fill="both",expand=True); self.tree.bind("<Double-1>",self.open_selected); self.tree.bind("<Button-3>",self.context)
        self.preview=tk.Text(main,height=7,wrap="word"); self.preview.pack(fill="x"); self.tree.bind("<<TreeviewSelect>>",self.show_preview)
    def refresh_places(self):
        self.places.delete(0,"end")
        for p in self.state["bookmarks"]: self.places.insert("end","★ "+p)
        for p in self.state["recent"][-10:][::-1]: self.places.insert("end","↻ "+p)
    def navigate(self,path):
        p=Path(path).expanduser()
        if not p.is_dir(): return
        self.current=p.resolve(); self.path.set(str(self.current)); self.tree.delete(*self.tree.get_children())
        try:
            for f in self.fs.list_dir(self.current):
                try:
                    d=self.fs.details(f); self.tree.insert("", "end", iid=str(f),text=f.name,values=(d["type"],"" if f.is_dir() else self._size(d["size"]),datetime.fromtimestamp(d["modified"]).strftime("%Y-%m-%d %H:%M")))
                except OSError: pass
        except PermissionError: messagebox.showerror("Access denied",str(p))
        self.refresh_places()
    def selected(self):
        s=self.tree.selection(); return Path(s[0]) if s else None
    def open_selected(self,_=None):
        p=self.selected()
        if not p:return
        if p.is_dir(): self.navigate(p)
        else:
            self.state["recent"]=(self.state["recent"]+[str(p)])[-30:]; self._save(); self.fs.open(p)
    def up(self): self.navigate(self.current.parent)
    def new_folder(self):
        n=simpledialog.askstring("New folder","Folder name:")
        if n:
            try:self.fs.create_folder(self.current,n);self.navigate(self.current)
            except OSError as e:messagebox.showerror("Error",str(e))
    def delete(self):
        p=self.selected()
        if p and messagebox.askyesno("Delete",f"Permanently delete {p.name}?"):
            try:self.fs.delete(p);self.navigate(self.current)
            except OSError as e:messagebox.showerror("Error",str(e))
    def rename(self):
        p=self.selected()
        if p:
            n=simpledialog.askstring("Rename","New name:",initialvalue=p.name)
            if n:self.fs.rename(p,n);self.navigate(self.current)
    def copy(self): self.clipboard=self.selected()
    def paste(self):
        if self.clipboard:
            try:self.fs.copy(self.clipboard,self.current);self.navigate(self.current)
            except OSError as e:messagebox.showerror("Error",str(e))
    def search(self):
        self.tree.delete(*self.tree.get_children())
        for p in self.fs.search(self.current,self.query.get()): self.tree.insert("","end",iid=str(p),text=p.name,values=("folder" if p.is_dir() else p.suffix,"",str(p.parent)))
    def bookmark(self):
        s=str(self.current)
        if s not in self.state["bookmarks"]:self.state["bookmarks"].append(s);self._save();self.refresh_places()
    def open_place(self,_):
        value=self.places.get("active")[2:];self.navigate(value) if Path(value).is_dir() else self.fs.open(value)
    def compress(self):
        p=self.selected()
        if p:
            out=filedialog.asksaveasfilename(defaultextension=".zip",initialfile=p.name+".zip")
            if out:self.fs.compress([p],out);self.navigate(self.current)
    def show_preview(self,_=None):
        self.preview.delete("1.0","end");p=self.selected()
        if not p:return
        try:
            if p.is_file() and p.suffix.lower() in {".txt",".py",".md",".json",".csv"}: self.preview.insert("end",p.read_text(errors="replace")[:4000])
            else:self.preview.insert("end",json.dumps(self.fs.details(p),indent=2))
        except OSError as e:self.preview.insert("end",str(e))
    def context(self,event):
        row=self.tree.identify_row(event.y)
        if row:self.tree.selection_set(row)
        m=tk.Menu(self.root,tearoff=0)
        for n,c in [("Open",self.open_selected),("Copy",self.copy),("Rename",self.rename),("Delete",self.delete),("Compress",self.compress)]:m.add_command(label=n,command=c)
        m.tk_popup(event.x_root,event.y_root)
    def toggle_dark(self):
        dark=self.root.cget("bg")!="#202124";bg="#202124" if dark else "SystemButtonFace";fg="#eeeeee" if dark else "black"
        self.root.configure(bg=bg);self.preview.configure(bg="#303134" if dark else "white",fg=fg)
    @staticmethod
    def _size(n):
        for u in ("B","KB","MB","GB"):
            if n<1024:return f"{n:.1f} {u}"
            n/=1024
        return f"{n:.1f} TB"
    def run(self): self.root.mainloop()
