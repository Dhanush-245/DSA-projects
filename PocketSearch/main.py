import argparse
from engine import SearchEngine
def main():
    p=argparse.ArgumentParser(description="PocketSearch crawler and search engine");p.add_argument("--db",default="search.db");sub=p.add_subparsers(dest="cmd",required=True)
    folder=sub.add_parser("index");folder.add_argument("path");crawl=sub.add_parser("crawl");crawl.add_argument("url");crawl.add_argument("--limit",type=int,default=20);query=sub.add_parser("search");query.add_argument("query")
    a=p.parse_args();e=SearchEngine(a.db)
    try:
        if a.cmd=="index":print(f"Indexed {e.index_folder(a.path)} documents")
        elif a.cmd=="crawl":print(f"Crawled {e.crawl(a.url,a.limit)} pages")
        else:
            for i,r in enumerate(e.search(a.query),1):print(f"\n{i}. {r['title']} ({r['score']})\n   {r['url']}\n   {r['snippet']}")
    finally:e.close()
if __name__=="__main__":main()
