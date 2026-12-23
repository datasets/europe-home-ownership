"""Build data/ from archive/: who owns the home they live in, by European country and year.
    python3 scripts/build.py        (standard library only)
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data"
NAMES = {"EU27_2020": "European Union"}
SKIP = {"EU", "EU28", "EU27_2007", "EA", "EA18", "EA19", "EA20", "EA21",  # older or overlapping groupings
        "XK", "UK"}  # outside the EU, EFTA and the candidate countries: Eurostat doesn't allow commercial reuse
TENURE = {"OWN": "owner_percent", "OWN_NL": "owner_no_mortgage_percent", "OWN_L": "owner_with_mortgage_percent",
          "RENT_MKT": "tenant_market_rent_percent", "RENT_FR": "tenant_reduced_rent_or_free_percent"}
INCOME = {"A_60": "owner_above_poverty_line_percent", "B_60": "owner_below_poverty_line_percent"}


def stop(msg):
    raise SystemExit("build: " + msg)


d = json.load(open(ROOT / "archive" / "ilc_lvho02.json"))
ids, size = d["id"], d["size"]
if ids != ["freq", "rskpovth", "hhcomp", "tenure", "unit", "geo", "time"]:
    stop(f"the table's layout has changed: {ids}")
codes = {k: list(v["category"]["index"]) for k, v in d["dimension"].items()}
labels = d["dimension"]["geo"]["category"]["label"]
if not set(TENURE) <= set(codes["tenure"]) or not set(INCOME) <= set(codes["rskpovth"]):
    stop("a tenure or income group is missing")
value, flag = {}, {}
for i, v in d["value"].items():
    n, key = int(i), []
    for name, s in zip(reversed(ids), reversed(size)):
        key.append(codes[name][n % s])
        n //= s
    _, income, _, tenure, _, geo, year = key[::-1]
    value[income, tenure, geo, int(year)] = v
    flag[income, tenure, geo, int(year)] = d.get("status", {}).get(i, "")

OUT.mkdir(exist_ok=True)
fmt = lambda v: "" if v is None else f"{v:.1f}"
n = 0
with open(OUT / "home-ownership.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["country", "country_code", "year", *TENURE.values(), *INCOME.values(), "new_method", "provisional_or_estimated"])
    for geo in sorted((g for g in codes["geo"] if g not in SKIP), key=lambda g: NAMES.get(g, labels[g])):
        for y in map(int, codes["time"]):
            own = value.get(("TOTAL", "OWN", geo, y))
            if own is None:
                continue
            t = {k: value.get(("TOTAL", k, geo, y)) for k in TENURE}
            if None not in t.values() and abs(t["OWN_L"] + t["OWN_NL"] - own) > 0.15:
                stop(f"{geo} {y}: owners with and without a mortgage don't add up")
            if None not in t.values() and abs(own + t["RENT_MKT"] + t["RENT_FR"] - 100) > 0.25:
                stop(f"{geo} {y}: owners and tenants don't add up to 100")
            if not 0 < own < 100:
                stop(f"{geo} {y}: {own}")
            fl = flag["TOTAL", "OWN", geo, y]
            w.writerow([NAMES.get(geo, labels[geo]), "EU" if geo == "EU27_2020" else {"EL": "GR"}.get(geo, geo), y,
                        *(fmt(v) for v in t.values()), *(fmt(value.get((k, "OWN", geo, y))) for k in INCOME),
                        "yes" if "b" in fl else "", "yes" if "p" in fl or "e" in fl else ""])
            n += 1
print(n, "rows, latest year", max(k[3] for k in value))
