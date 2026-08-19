from __future__ import annotations
import json
from collections import deque
from pathlib import Path
from trie import Trie

def edit_distance(a,b):
    row=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        new=[i]
        for j,cb in enumerate(b,1):new.append(min(new[-1]+1,row[j]+1,row[j-1]+(ca!=cb)))
        row=new
    return row[-1]

class AutocompleteEngine:
    def __init__(self,history_file=None):
        self.trie=Trie();self.history_file=Path(history_file) if history_file else None;self.recent=deque(maxlen=50);self._load_history()
    def add(self,word,frequency=1):self.trie.insert(word.strip(),frequency)
    def load_words(self,path):
        for line in Path(path).read_text().splitlines():
            if line.strip():
                word,*count=line.rsplit(maxsplit=1);self.add(word,int(count[0]) if count and count[0].isdigit() else 1)
    def suggest(self,prefix,limit=8,fuzzy=True):
        exact=self.trie.suggestions(prefix,limit)
        if fuzzy and len(exact)<limit:
            candidates=sorted(((edit_distance(prefix.lower(),w[:len(prefix)]),w) for w in self.trie.words()),key=lambda x:(x[0],x[1]))
            exact.extend(w for d,w in candidates if d<=2 and w not in exact)
        recent=list(reversed(self.recent))
        if recent:
            # Recent selections take precedence while preserving trie frequency order.
            exact.sort(key=lambda w: (w not in recent, recent.index(w) if w in recent else 999))
        return exact[:limit]
    def select(self,word):
        self.add(word,2)
        if word in self.recent:self.recent.remove(word)
        self.recent.append(word);self._save_history()
    def _load_history(self):
        if self.history_file and self.history_file.exists():
            try:self.recent.extend(json.loads(self.history_file.read_text()))
            except (ValueError,OSError):pass
    def _save_history(self):
        if self.history_file:self.history_file.write_text(json.dumps(list(self.recent)))
