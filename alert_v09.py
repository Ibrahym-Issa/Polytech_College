import json
from pathlib import Path

def check_alert(rows, since, until, threshold=2):
    errors = [
        r for r in rows
        if since <= r["timestamp"] <= until and r["priority"] <= 3
    ]
    status = "ALERT" if len(errors) >= threshold else "OK"
    return len(errors), status

rows_v09 = [json.loads(x) for x in Path("v09.jsonl").read_text().splitlines()]
err_count, result = check_alert(rows_v09, "2026-12-14T10:09:00", "2026-12-14T10:23:00")
print(f"V=9 (10:09..10:23): қате саны = {err_count} -> {result}")

test_0 = [{"timestamp": "2026-12-14T10:10:00", "priority": 6}]
test_1 = [{"timestamp": "2026-12-14T10:10:00", "priority": 3}]
test_2 = [
    {"timestamp": "2026-12-14T10:10:00", "priority": 3},
    {"timestamp": "2026-12-14T10:12:00", "priority": 2},
]

for idx, sample in enumerate([test_0, test_1, test_2]):
    c, st = check_alert(sample, "2026-12-14T10:09:00", "2026-12-14T10:23:00")
    print(f"Тест ({idx} қате): саны = {c} -> {st}")
