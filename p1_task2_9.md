# 1/3 жұп • 2-тапсырма: Қызмет бойынша іздеу
**Нұсқа (V):** 9

## Командалар
```bash
python3 loglab.py --v 9 --unit nginx --summary
python3 loglab.py --v 9 --unit nginx
python3 loglab.py --v 9 --unit sshd --summary
python3 loglab.py --v 9 --unit sshd
```

## Нәтиже (мәтіндік дәлел)
**1. `nginx` жиынтығы (`--summary`):**
```json
{
  "count": 18,
  "hosts": {
    "web-09": 18
  },
  "units": {
    "nginx": 18
  }
}
```
**`nginx` алғашқы екі жазбасы:**
```json
{"timestamp": "2026-12-14T10:03:00", "host": "web-09", "unit": "nginx", "priority": 6, "message": "request completed", "variant": 9}
{"timestamp": "2026-12-14T10:06:00", "host": "web-09", "unit": "nginx", "priority": 6, "message": "request completed", "variant": 9}
```

**2. `sshd` жиынтығы (`--summary`):**
```json
{
  "count": 6,
  "hosts": {
    "web-09": 2,
    "db-09": 2,
    "api-09": 2
  },
  "units": {
    "sshd": 6
  }
}
```
**`sshd` алғашқы екі жазбасы:**
```json
{"timestamp": "2026-12-14T10:00:00", "host": "web-09", "unit": "sshd", "priority": 4, "message": "Failed password", "variant": 9}
{"timestamp": "2026-12-14T10:10:00", "host": "db-09", "unit": "sshd", "priority": 4, "message": "Failed password", "variant": 9}
```

## Салыстыру және қорытынды
Веб-сервер (`nginx`) барлығы **18** жазба қалдырған және олардың барлығы тек `web-09` хостында тіркелген. Ал `sshd` қашықтан кіру қызметі **6** жазба генерациялаған, бірақ олар барлық үш серверге (`web-09`, `db-09`, `api-09` — әрқайсысында 2-ден) таралған және барлығы сәтсіз кіру әрекеттері (`priority: 4`) болып табылады.
