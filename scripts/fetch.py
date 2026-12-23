"""Download Eurostat's housing tenure table (ilc_lvho02) for all household types together.
    python3 scripts/fetch.py        (standard library only)

Writes archive/ilc_lvho02.json (JSON-stat: everyone, and people above and below the poverty line) and archive/sources.json.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
# The EU, its members, EFTA and the candidate countries. Eurostat also has Kosovo and the United Kingdom (to 2018),
# but doesn't allow commercial reuse of figures for countries outside those groups.
GEO = ("EU27_2020 BE BG CZ DK DE EE IE EL ES FR HR IT CY LV LT LU HU MT NL AT PL PT RO SI SK FI SE "
       "IS NO CH ME MK AL RS TR")
URL = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ilc_lvho02?format=JSON&lang=en&hhcomp=TOTAL" + "".join(f"&geo={g}" for g in GEO.split())

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=180) as r:
            body = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {e}")
        time.sleep(10 * attempt)
d = json.loads(body)
if not d.get("value"):
    raise SystemExit("fetch: Eurostat returned no values")
ARCHIVE.mkdir(exist_ok=True)
(ARCHIVE / "ilc_lvho02.json").write_bytes(body)
(ARCHIVE / "sources.json").write_text(json.dumps({
    "retrieved": datetime.date.today().isoformat(), "userAgent": UA,
    "files": [{"name": "ilc_lvho02.json", "url": URL, "bytes": len(body), "updatedByEurostat": d["updated"],
               "sha256": hashlib.sha256(body).hexdigest()}]}, indent=2) + "\n")
print(len(body), "bytes,", len(d["value"]), "values, updated", d["updated"])
