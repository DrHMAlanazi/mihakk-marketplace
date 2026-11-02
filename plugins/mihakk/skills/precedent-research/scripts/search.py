import argparse,json
from pathlib import Path
from mihakk_retrieval import PrecedentIndex
p=argparse.ArgumentParser();p.add_argument("query",nargs="?");p.add_argument("--page");p.add_argument("--top-k",type=int,default=5);a=p.parse_args()
i=PrecedentIndex(Path(__file__).resolve().parents[1]/"references/precedents.sqlite3")
print(json.dumps(i.get_page(a.page) if a.page else i.search(a.query or "",a.top_k),ensure_ascii=False,indent=2))
