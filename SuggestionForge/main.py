from pathlib import Path
from search import AutocompleteEngine
def main():
    base=Path(__file__).parent;e=AutocompleteEngine(base/"history.json");e.load_words(base/"dataset.txt")
    print("Type a prefix (blank exits). Select with its number.")
    while True:
        q=input("search> ").strip()
        if not q:break
        choices=e.suggest(q)
        for i,w in enumerate(choices,1):print(f"{i}. {w}")
        selected=input("select # (Enter to skip): ").strip()
        if selected.isdigit() and 0<int(selected)<=len(choices):e.select(choices[int(selected)-1])
if __name__=="__main__":main()
