from __future__ import annotations
from dataclasses import dataclass,field

@dataclass
class TrieNode:
    children:dict[str,"TrieNode"]=field(default_factory=dict); frequency:int=0; terminal:bool=False

class Trie:
    def __init__(self):self.root=TrieNode()
    def insert(self,word,frequency=1):
        node=self.root
        for ch in word.lower():node=node.children.setdefault(ch,TrieNode())
        node.terminal=True;node.frequency+=frequency
    def remove(self,word):
        node=self.root
        for ch in word.lower():
            if ch not in node.children:return False
            node=node.children[ch]
        existed=node.terminal;node.terminal=False;node.frequency=0;return existed
    def suggestions(self,prefix,limit=10):
        node=self.root
        for ch in prefix.lower():
            if ch not in node.children:return []
            node=node.children[ch]
        found=[]
        def dfs(n,text):
            if n.terminal:found.append((text,n.frequency))
            for ch,child in n.children.items():dfs(child,text+ch)
        dfs(node,prefix.lower());return [w for w,_ in sorted(found,key=lambda x:(-x[1],x[0]))[:limit]]
    def words(self):return self.suggestions("",10**9)
