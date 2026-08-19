from __future__ import annotations
import json, threading, time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

@dataclass
class Node:
    key: Any=None; value: Any=None; expires_at: float|None=None; prev: "Node|None"=None; next: "Node|None"=None

class LRUCache:
    def __init__(self,capacity:int,default_ttl:float|None=None):
        if capacity<=0: raise ValueError("capacity must be positive")
        self.capacity=capacity;self.default_ttl=default_ttl;self._nodes={};self._head=Node();self._tail=Node();self._head.next=self._tail;self._tail.prev=self._head;self._lock=threading.RLock()
    def _expired(self,n):return n.expires_at is not None and time.time()>=n.expires_at
    def _unlink(self,n):n.prev.next=n.next;n.next.prev=n.prev
    def _front(self,n):n.next=self._head.next;n.prev=self._head;self._head.next.prev=n;self._head.next=n
    def put(self,key,value,ttl=None):
        with self._lock:
            if key in self._nodes:self._unlink(self._nodes[key])
            expiry=time.time()+(self.default_ttl if ttl is None else ttl) if (self.default_ttl if ttl is None else ttl) is not None else None
            n=Node(key,value,expiry);self._nodes[key]=n;self._front(n)
            while len(self._nodes)>self.capacity:self.remove(self._tail.prev.key)
    def get(self,key,default=None):
        with self._lock:
            n=self._nodes.get(key)
            if n is None:return default
            if self._expired(n):self.remove(key);return default
            self._unlink(n);self._front(n);return n.value
    def remove(self,key):
        with self._lock:
            n=self._nodes.pop(key,None)
            if n:self._unlink(n);return n.value
    def display(self):
        with self._lock:
            result=[];n=self._head.next
            while n is not self._tail:
                nxt=n.next
                if self._expired(n):self.remove(n.key)
                else:result.append((n.key,n.value))
                n=nxt
            return result
    def __len__(self):return len(self.display())
    def save(self,path):
        payload={"capacity":self.capacity,"default_ttl":self.default_ttl,"items":[]};now=time.time()
        for k,v in reversed(self.display()):
            n=self._nodes[k];payload["items"].append([k,v,None if n.expires_at is None else max(0,n.expires_at-now)])
        Path(path).write_text(json.dumps(payload,indent=2))
    @classmethod
    def load(cls,path):
        data=json.loads(Path(path).read_text());c=cls(data["capacity"],data["default_ttl"])
        for k,v,ttl in data["items"]:c.put(k,v,ttl)
        return c
