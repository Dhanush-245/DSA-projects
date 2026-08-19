from __future__ import annotations
import math,re,sqlite3,urllib.parse,urllib.request
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

TOKEN_RE=re.compile(r"[a-zA-Z0-9']{2,}")
def tokenize(text):return [w.lower() for w in TOKEN_RE.findall(text)]

class PageParser(HTMLParser):
    def __init__(self):super().__init__();self.text=[];self.links=[];self.title="";self._in_title=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="a" and a.get("href"):self.links.append(a["href"])
        if tag=="title":self._in_title=True
    def handle_endtag(self,tag):
        if tag=="title":self._in_title=False
    def handle_data(self,data):
        self.text.append(data)
        if self._in_title:self.title+=data

class SearchEngine:
    def __init__(self,db="search.db"):
        self.db=sqlite3.connect(db);self.db.row_factory=sqlite3.Row;self.db.executescript("""
        CREATE TABLE IF NOT EXISTS pages(id INTEGER PRIMARY KEY,url TEXT UNIQUE,title TEXT,body TEXT);
        CREATE TABLE IF NOT EXISTS terms(term TEXT,page_id INTEGER,count INTEGER,PRIMARY KEY(term,page_id));
        CREATE INDEX IF NOT EXISTS term_idx ON terms(term);CREATE TABLE IF NOT EXISTS history(query TEXT,created DATETIME DEFAULT CURRENT_TIMESTAMP);
        """)
    def index(self,url,title,body):
        cur=self.db.execute("INSERT INTO pages(url,title,body) VALUES(?,?,?) ON CONFLICT(url) DO UPDATE SET title=excluded.title,body=excluded.body RETURNING id",(url,title,body));pid=cur.fetchone()[0]
        self.db.execute("DELETE FROM terms WHERE page_id=?",(pid,));counts=Counter(tokenize(title+" "+body))
        self.db.executemany("INSERT INTO terms VALUES(?,?,?)",((w,pid,c) for w,c in counts.items()));self.db.commit();return pid
    def add_file(self,path):
        p=Path(path);raw=p.read_text(errors="replace")
        if p.suffix.lower() in {".html",".htm"}:parser=PageParser();parser.feed(raw);return self.index(p.resolve().as_uri(),parser.title or p.name," ".join(parser.text))
        return self.index(p.resolve().as_uri(),p.name,raw)
    def index_folder(self,path):
        count=0
        for p in Path(path).rglob("*"):
            if p.is_file() and p.suffix.lower() in {".txt",".md",".html",".htm"}:
                self.add_file(p);count+=1
        return count
    def crawl(self,start,max_pages=20,same_domain=True):
        origin=urllib.parse.urlparse(start).netloc;queue=[start];seen=set()
        while queue and len(seen)<max_pages:
            url=queue.pop(0)
            if url in seen:continue
            try:
                req=urllib.request.Request(url,headers={"User-Agent":"PocketSearch/1.0"});html=urllib.request.urlopen(req,timeout=8).read().decode("utf-8","replace")
            except Exception:continue
            parser=PageParser();parser.feed(html);self.index(url,parser.title or url," ".join(parser.text));seen.add(url)
            for link in parser.links:
                absolute=urllib.parse.urljoin(url,link);parsed=urllib.parse.urlparse(absolute)
                if parsed.scheme in {"http","https"} and (not same_domain or parsed.netloc==origin):queue.append(absolute.split("#")[0])
        return len(seen)
    def search(self,query,limit=10):
        words=tokenize(query)
        if not words:return []
        total=self.db.execute("SELECT COUNT(*) FROM pages").fetchone()[0] or 1;scores=Counter()
        for word in words:
            rows=self.db.execute("SELECT page_id,count FROM terms WHERE term=?",(word,)).fetchall();idf=math.log((total+1)/(len(rows)+1))+1
            for r in rows:scores[r["page_id"]]+=(1+math.log(r["count"]))*idf
        results=[]
        for pid,score in scores.most_common(limit):
            p=self.db.execute("SELECT * FROM pages WHERE id=?",(pid,)).fetchone();results.append({"title":p["title"],"url":p["url"],"score":round(score,3),"snippet":self._snippet(p["body"],words)})
        self.db.execute("INSERT INTO history(query) VALUES(?)",(query,));self.db.commit();return results
    @staticmethod
    def _snippet(text,words,size=180):
        lower=text.lower();positions=[lower.find(w) for w in words if lower.find(w)>=0];start=max(0,(min(positions) if positions else 0)-50);snippet=" ".join(text[start:start+size].split())
        return ("…" if start else "")+snippet+("…" if start+size<len(text) else "")
    def history(self,limit=20):return [r[0] for r in self.db.execute("SELECT query FROM history ORDER BY created DESC LIMIT ?",(limit,))]
    def close(self):self.db.close()
