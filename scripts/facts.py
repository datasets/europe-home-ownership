"""Print the figures quoted in README.md, datapackage.json and FACT.md:  python3 scripts/facts.py"""
import csv, pathlib
R = list(csv.DictReader(open(pathlib.Path(__file__).resolve().parent.parent / "data/home-ownership.csv")))
last = max(int(r["year"]) for r in R)
f = lambda r, k: float(r[k + "_percent"]) if r[k + "_percent"] else None
now = sorted((r for r in R if int(r["year"]) == last), key=lambda r: f(r, "owner"))
print(last, len(now), "places:", [(r["country"], f(r, "owner")) for r in now])
print("most owners without a mortgage:", sorted(((f(r, "owner_no_mortgage"), r["country"]) for r in now), reverse=True)[:8])
print("most owners with a mortgage:", sorted(((f(r, "owner_with_mortgage"), r["country"]) for r in now), reverse=True)[:6])
print("most tenants at market rent:", sorted(((f(r, "tenant_market_rent"), r["country"]) for r in now), reverse=True)[:5])
print("gap above/below poverty line:", sorted(((round(f(r, "owner_above_poverty_line") - f(r, "owner_below_poverty_line"), 1), r["country"], f(r, "owner_above_poverty_line"), f(r, "owner_below_poverty_line")) for r in now), reverse=True))
ch = []
for c in sorted({r["country"] for r in R}):
    s = {int(r["year"]): r for r in R if r["country"] == c}
    if 2010 in s and last in s and not any(s[y]["new_method"] for y in s if y > 2010):
        ch.append((round(f(s[last], "owner") - f(s[2010], "owner"), 1), c, f(s[2010], "owner"), f(s[last], "owner")))
print(f"change 2010 to {last}, only places with no change of method in between:", sorted(ch))
print("earlier latest years:", {c: max(int(r["year"]) for r in R if r["country"] == c) for c in {r["country"] for r in R} if max(int(r["year"]) for r in R if r["country"] == c) < last})
