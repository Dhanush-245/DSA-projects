import json
from pathlib import Path
from graph import RouteGraph
def load_graph():
    data=json.loads((Path(__file__).parent/"cities.json").read_text());g=RouteGraph()
    for n,c in data["cities"].items():g.add_city(n,*c)
    for a,b,d in data["roads"]:g.connect(a,b,d)
    return g
def main():
    g=load_graph();print("Cities:",", ".join(g.edges));start=input("Start: ").strip();goal=input("Destination: ").strip()
    if start not in g.edges or goal not in g.edges:print("Unknown city");return
    path,distance=g.astar(start,goal);print(" → ".join(path));print(f"Distance: {distance:.0f} km");f=g.fuel_estimate(distance);print(f"Fuel: {f['litres']:.1f} L, estimated cost: ₹{f['cost']:.0f}")
if __name__=="__main__":main()
