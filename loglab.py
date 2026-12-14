import argparse,json,collections
from pathlib import Path
p=argparse.ArgumentParser(description="Оқу логтарын талдау (Linux қызметі емес)")
p.add_argument("--v",type=int,required=True,choices=range(1,27))
p.add_argument("--unit");p.add_argument("--host");p.add_argument("--priority",type=int,choices=range(8));p.add_argument("--since");p.add_argument("--until");p.add_argument("--contains");p.add_argument("--summary",action="store_true");p.add_argument("--out")
a=p.parse_args(); rows=[json.loads(x) for x in (Path(__file__).parent/f"v{a.v:02}.jsonl").read_text().splitlines()]
rows=[r for r in rows if (not a.unit or r["unit"]==a.unit) and (not a.host or r["host"]==a.host) and (a.priority is None or r["priority"]<=a.priority) and (not a.since or r["timestamp"]>=a.since) and (not a.until or r["timestamp"]<=a.until) and (not a.contains or a.contains.lower() in r["message"].lower())]
result=json.dumps({"count":len(rows),"hosts":dict(collections.Counter(r["host"] for r in rows)),"units":dict(collections.Counter(r["unit"] for r in rows))},ensure_ascii=False,indent=2) if a.summary else "\n".join(json.dumps(r,ensure_ascii=False) for r in rows)
print(result)
if a.out: Path(a.out).write_text(result+"\n",encoding="utf-8")
