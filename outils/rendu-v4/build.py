import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import POSTS
from template import slide_html

OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/wan-html"
only = sys.argv[2:]
jobs = []
for p in POSTS:
    if only and p["dir"] not in only:
        continue
    n = len(p["slides"])
    d = os.path.join(OUT, p["dir"]); os.makedirs(d, exist_ok=True)
    for i, s in enumerate(p["slides"], 1):
        f = os.path.join(d, f"slide{i}.html")
        open(f, "w").write(slide_html(p, s, i, n))
        jobs.append({"html": f, "dir": p["dir"], "i": i})
json.dump(jobs, open(os.path.join(OUT, "jobs.json"), "w"))
print(len(jobs), "slides")
