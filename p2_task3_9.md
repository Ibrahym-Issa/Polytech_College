# 2/3 жұп • 3-тапсырма: Қызметтерді бөлу
**Нұсқа (V):** 9

## Командалар
```bash
python3 loglab.py --v 9 --unit nginx --out nginx_9.jsonl
python3 loglab.py --v 9 --unit nginx --summary

python3 loglab.py --v 9 --unit postgresql --out postgresql_9.jsonl
python3 loglab.py --v 9 --unit postgresql --summary

python3 loglab.py --v 9 --unit api --out api_9.jsonl
python3 loglab.py --v 9 --unit api --summary
```

## Нәтиже (мәтіндік дәлел)
1. **`nginx` (`nginx_9.jsonl`):** `{"count": 18, "hosts": {"web-09": 18}, "units": {"nginx": 18}}`
2. **`postgresql` (`postgresql_9.jsonl`):** `{"count": 18, "hosts": {"db-09": 18}, "units": {"postgresql": 18}}`
3. **`api` (`api_9.jsonl`):** `{"count": 18, "hosts": {"api-09": 18}, "units": {"api": 18}}`

## Қызметтер кестесі

| Қызмет (`unit`) | Шығыс файлы | Жазба саны | Дереккөз хосты | Негізгі мазмұны |
|---|---|---|---|---|
| `nginx` | `nginx_9.jsonl` | 18 | `web-09` | 14 штаттық сұраныс (деңгей 6), 4 `upstream timeout` (деңгей 3) |
| `postgresql` | `postgresql_9.jsonl` | 18 | `db-09` | 18 штаттық сұраныс (деңгей 6) |
| `api` | `api_9.jsonl` | 18 | `api-09` | 14 штаттық сұраныс (деңгей 6), 3 пул ескертуі (деңгей 4), 1 қалпына келу (деңгей 5) |

## Бөлу себебі және қорытынды
Жасалған үш файлдың (`nginx_9.jsonl`, `postgresql_9.jsonl`, `api_9.jsonl`) әрқайсысында 18 жазбадан сақталды (жалпы 60 жазбаның қалған 6-уы `sshd` қызметіне тиесілі). Журналдарды қызметтер бойынша бөлу ақаулық кезінде қажетсіз ақпаратты алып тастап, әр компоненттің (веб-сервер, API, дерекқор) күйін жеке-жеке жедел диагностикалау үшін қажет.
