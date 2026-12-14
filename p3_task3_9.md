# 3/3 жұп • 3-тапсырма: Дабыл ережесі
**Нұсқа (V):** 9

## Жеке уақыт аралығы
* Басталуы (V): `2026-12-14T10:09:00`
* Аяқталуы (V + 14): `2026-12-14T10:23:00`

## Python дабыл алгоритмі (`alert_v09.py`)
```python
import json
from pathlib import Path

def check_alert(rows, since, until, threshold=2):
    errors = [
        r for r in rows
        if since <= r["timestamp"] <= until and r["priority"] <= 3
    ]
    status = "ALERT" if len(errors) >= threshold else "OK"
    return len(errors), status

# 1. Жеке нұсқа деректерімен тексеру (v09.jsonl, 10:09 - 10:23)
rows_v09 = [json.loads(x) for x in Path("v09.jsonl").read_text().splitlines()]
err_count, result = check_alert(rows_v09, "2026-12-14T10:09:00", "2026-12-14T10:23:00")
print(f"V=9 (10:09..10:23): қате саны = {err_count} -> {result}")

# 2. Жасанды мысалдармен тексеру (0, 1, 2 қате)
test_0 = [{"timestamp": "2026-12-14T10:10:00", "priority": 6}]
test_1 = [{"timestamp": "2026-12-14T10:10:00", "priority": 3}]
test_2 = [
    {"timestamp": "2026-12-14T10:10:00", "priority": 3},
    {"timestamp": "2026-12-14T10:12:00", "priority": 2},
]

for idx, sample in enumerate([test_0, test_1, test_2]):
    c, st = check_alert(sample, "2026-12-14T10:09:00", "2026-12-14T10:23:00")
    print(f"Тест ({idx} қате): саны = {c} -> {st}")
```

## Орындау нәтижесі
```text
V=9 (10:09..10:23): қате саны = 4 -> ALERT
Тест (0 қате): саны = 0 -> OK
Тест (1 қате): саны = 1 -> OK
Тест (2 қате): саны = 2 -> ALERT
```

## Қорытынды
Әзірленген алгоритм `10:09–10:23` аралығында `priority <= 3` шартына сай келетін **4** қатені анықтап, шекті мәннен (`>= 2`) асқандықтан **ALERT** күйін қайтарды. Үш бақылау тесті шекаралық жағдайларда (0 және 1 қате кезінде `OK`, 2 қате кезінде `ALERT`) алгоритмнің дұрыс жұмыс істейтінін дәлелдеді.
