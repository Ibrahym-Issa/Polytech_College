# 1/3 жұп • 5-тапсырма: Қате іздеу
**Нұсқа (V):** 9

## Командалар
```bash
python3 loglab.py --v 9 --contains timeout
python3 loglab.py --v 9 --contains refused
```

## Нәтиже (мәтіндік дәлел)
**`--contains timeout` нәтижесі (4 жазба):**
```json
{"timestamp": "2026-12-14T10:12:00", "host": "web-09", "unit": "nginx", "priority": 3, "message": "upstream timeout", "variant": 9}
{"timestamp": "2026-12-14T10:15:00", "host": "web-09", "unit": "nginx", "priority": 3, "message": "upstream timeout", "variant": 9}
{"timestamp": "2026-12-14T10:18:00", "host": "web-09", "unit": "nginx", "priority": 3, "message": "upstream timeout", "variant": 9}
{"timestamp": "2026-12-14T10:21:00", "host": "web-09", "unit": "nginx", "priority": 3, "message": "upstream timeout", "variant": 9}
```
**`--contains refused` нәтижесі:** 0 жазба (бос нәтиже).

## Табылған оқиғалар кестесі

| № | Уақыт (`timestamp`) | Хост (`host`) | Қызмет (`unit`) | Хабарлама (`message`) |
|---|---|---|---|---|
| 1 | 2026-12-14T10:12:00 | web-09 | nginx | upstream timeout |
| 2 | 2026-12-14T10:15:00 | web-09 | nginx | upstream timeout |
| 3 | 2026-12-14T10:18:00 | web-09 | nginx | upstream timeout |
| 4 | 2026-12-14T10:21:00 | web-09 | nginx | upstream timeout |

## Болжам және тексеру жоспары
* **Ықтимал болжам:** `web-09` серверіндегі `nginx` проксиі бэкенд-серверден (`api-09`) жауап күту уақытының асып кетуіне (`upstream timeout`) байланысты сайт баяулаған, ал қосылым толық бұғатталмаған (`refused` жоқ).
* **Қосымша тексеру:** `api-09` хостындағы `api` қызметінің дәл осы `10:11–10:23` уақыт аралығындағы журналын (`python3 loglab.py --v 9 --host api-09 --since 2026-12-14T10:10:00 --until 2026-12-14T10:24:00`) және `nginx` проксиінің `proxy_read_timeout` баптауларын тексеру болжамды растайды.
