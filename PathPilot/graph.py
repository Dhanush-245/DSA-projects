from __future__ import annotations
import heapq,math
from collections import deque

class RouteGraph:
    def __init__(self):self.edges={};self.coords={}
    def add_city(self,name,lat=None,lon=None):
        self.edges.setdefault(name,{})
        if lat is not None:self.coords[name]=(lat,lon)
    def connect(self,a,b,distance,bidirectional=True):
        self.add_city(a);self.add_city(b);self.edges[a][b]=float(distance)
        if bidirectional:self.edges[b][a]=float(distance)
    def bfs(self,start,goal):
        q=deque([(start,[start])]);seen={start}
        while q:
            node,path=q.popleft()
            if node==goal:return path
            for nxt in self.edges[node]:
                if nxt not in seen:seen.add(nxt);q.append((nxt,path+[nxt]))
        return []
    def dfs(self,start,goal):
        stack=[(start,[start])];seen=set()
        while stack:
            node,path=stack.pop()
            if node==goal:return path
            if node in seen:continue
            seen.add(node);stack.extend((n,path+[n]) for n in reversed(self.edges[node]) if n not in seen)
        return []
    def dijkstra(self,start,goal):return self._best(start,goal,lambda _:0)
    def astar(self,start,goal):return self._best(start,goal,lambda n:self._heuristic(n,goal))
    def _best(self,start,goal,h):
        heap=[(h(start),0,start,[start])];best={start:0}
        while heap:
            _,cost,node,path=heapq.heappop(heap)
            if node==goal:return path,cost
            if cost>best[node]:continue
            for nxt,w in self.edges[node].items():
                nc=cost+w
                if nc<best.get(nxt,math.inf):best[nxt]=nc;heapq.heappush(heap,(nc+h(nxt),nc,nxt,path+[nxt]))
        return [],math.inf
    def _heuristic(self,a,b):
        if a not in self.coords or b not in self.coords:return 0
        lat1,lon1=self.coords[a];lat2,lon2=self.coords[b]
        p1,p2=math.radians(lat1),math.radians(lat2);dp=math.radians(lat2-lat1);dl=math.radians(lon2-lon1)
        x=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
        return 6371*2*math.atan2(math.sqrt(x),math.sqrt(1-x))
    def floyd_warshall(self):
        nodes=list(self.edges);d={(a,b):(0 if a==b else self.edges[a].get(b,math.inf)) for a in nodes for b in nodes}
        for k in nodes:
            for i in nodes:
                for j in nodes:d[i,j]=min(d[i,j],d[i,k]+d[k,j])
        return d
    def route_distance(self,path):return sum(self.edges[a][b] for a,b in zip(path,path[1:]))
    @staticmethod
    def fuel_estimate(distance,mileage=15,fuel_price=100):return {"litres":distance/mileage,"cost":distance/mileage*fuel_price}
