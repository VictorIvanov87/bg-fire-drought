# Суша, време и пожарна активност в България (2012–2025)

Курсов проект по „Скриптови езици за ИИ“.

**Въпрос:** как сушата, горещината и вятърът през предходните дни са свързани
с пожарната активност в България?

## Данни

Сателитни засичания на активни пожари от NASA FIRMS, сензор VIIRS (S-NPP), 375 m.
Източник: https://firms.modaps.eosdis.nasa.gov/country/

Едно засичане е горещ пиксел, а не отделен пожар.

## Стартиране

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python data/download_fires.py
```
