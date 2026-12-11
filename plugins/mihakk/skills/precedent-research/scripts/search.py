import argparse,json
from pathlib import Path
from mihakk_retrieval import PrecedentIndex
p=argparse.ArgumentParser();p.add_argument("query",nargs="?")
mode=p.add_mutually_exclusive_group();mode.add_argument("--page");mode.add_argument("--document")
p.add_argument("--top-k",type=int,default=5);a=p.parse_args()
i=PrecedentIndex(Path(__file__).resolve().parents[1]/"references/precedents.sqlite3")
result=i.get_document(a.document) if a.document else i.get_page(a.page) if a.page else i.search(a.query or "",a.top_k)
print(json.dumps(result,ensure_ascii=False,indent=2))
