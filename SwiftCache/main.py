from cache import LRUCache

def main():
    cache=LRUCache(3)
    print("SwiftCache commands: put KEY VALUE, get KEY, remove KEY, show, quit")
    while True:
        try:parts=input("cache> ").split(maxsplit=2)
        except (EOFError,KeyboardInterrupt):break
        if not parts:continue
        cmd=parts[0].lower()
        if cmd in {"q","quit","exit"}:break
        try:
            if cmd=="put":cache.put(parts[1],parts[2]);print("OK")
            elif cmd=="get":print(cache.get(parts[1],"MISS"))
            elif cmd=="remove":print(cache.remove(parts[1]))
            elif cmd in {"show","display"}:print(cache.display())
            else:print("Unknown command")
        except IndexError:print("Missing argument")
if __name__=="__main__":main()
