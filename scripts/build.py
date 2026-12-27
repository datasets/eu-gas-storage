#!/usr/bin/env python3
"""How much natural gas is in store in the EU and in 21 European countries at the end of each month, from Eurostat
(table nrg_stk_gasm).

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
Python standard library only.
"""
import csv, datetime, gzip, io, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
# closing stock on national territory, natural gas, terajoules (gross calorific value)
URL = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_stk_gasm/M.STKCL_NAT.G3000.TJ_GCV.?format=TSV&startPeriod=2016-01"
RAW = ROOT / "archive" / "nrg_stk_gasm-closing.tsv.gz"
MEMBERS = "AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()
NO_STORES = {"CY", "EE", "FI", "IE", "LU", "SE", "SI"}   # members with little or no storage; only these may be missing where we add up the EU total
# Eurostat code: (our code, name): places that have held about 2 TWh or more since 2016 and still report
GEO = {"EU27_2020": ("EU27", "European Union"), "AT": ("AT", "Austria"), "BE": ("BE", "Belgium"), "BG": ("BG", "Bulgaria"), "HR": ("HR", "Croatia"), "CZ": ("CZ", "Czechia"), "DK": ("DK", "Denmark"), "FR": ("FR", "France"), "DE": ("DE", "Germany"), "EL": ("GR", "Greece"), "HU": ("HU", "Hungary"), "IT": ("IT", "Italy"),
       "LV": ("LV", "Latvia"), "LT": ("LT", "Lithuania"), "NL": ("NL", "Netherlands"), "PL": ("PL", "Poland"), "PT": ("PT", "Portugal"), "RO": ("RO", "Romania"), "RS": ("RS", "Serbia"), "SK": ("SK", "Slovakia"), "ES": ("ES", "Spain"), "TR": ("TR", "Turkey")}
# Until 2018 (Netherlands) and 2020 (Denmark) the figures seem to include gas that must stay underground; a five-year average is given only when all five years are counted the new way
SAME_SINCE = {"NL": 2019, "DK": 2021, "EU27": 2021}
live = "--offline" not in sys.argv
if live:
    for i in range(5):
        try: b = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=180).read(); break
        except OSError:
            if i == 4: raise
            time.sleep(15 * (i + 1))
    b = gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b; assert b.startswith(b"freq,stk_flow,siec,unit,geo") and b.count(b"\n") > 30, ("not the table", b[:200]); RAW.write_bytes(gzip.compress(b, 9, mtime=0))
r = csv.reader(io.TextIOWrapper(gzip.open(RAW), "utf-8"), delimiter="\t"); h = next(r); assert h[0] == "freq,stk_flow,siec,unit,geo\\TIME_PERIOD", h[0]
V = {}
for line in r:
    key, geo = line[0].rsplit(",", 1); assert key == "M,STKCL_NAT,G3000,TJ_GCV" and geo not in V, line[0]; V[geo] = {}
    for p, v in zip(h[1:], line[1:]):
        v = v.split()
        if v and v[0] != ":": V[geo][p.strip()] = float(v[0]) / 3600   # terawatt hours
assert set(GEO) | set(MEMBERS) <= set(V), ("countries gone", (set(GEO) | set(MEMBERS)) - set(V))
eu = V["EU27_2020"]; num = lambda m: int(m[:4]) * 12 + int(m[5:])
for m in sorted(V["DE"]):
    absent = {c for c in MEMBERS if m not in V[c]}; total = sum(V[c].get(m, 0) for c in MEMBERS)
    if m in eu: assert not absent - NO_STORES and abs(total - eu[m]) < 1, ("EU total is not the sum of its members", m, total, eu[m], absent)
    elif "2019-01" <= m <= "2021-02": assert not absent - NO_STORES, ("large member missing", m, absent); eu[m] = total   # Eurostat gives no EU total here
# Eurostat sometimes prints 0 for a month it has no figure for (Spain, August 2026). Stores do not empty in a month: leave out the country and the EU total then.
for c in MEMBERS:
    before = 0
    for m in sorted(V[c]):
        if V[c][m] == 0 and before > 2: print("no figure:", c, m); V[c][m] = eu[m] = None
        else: before = V[c][m]
rows = []
for g, (code, name) in sorted(GEO.items(), key=lambda t: (t[1][0] != "EU27", t[1][1])):
    s = V[g]; k = sorted(s); newest = max(m for m in k if s[m] is not None); assert k[0] == {"RS": "2017-01"}.get(code, "2016-01") and all(num(b) - num(a) == 1 for a, b in zip(k, k[1:])) and all(v is None or -1 < v < 1400 for v in s.values()), ("month missing or not plausible", g)
    if live: assert (datetime.date.today() - datetime.date.fromisoformat(newest + "-01")).days <= (190 if code == "EU27" else 200 if code in ("DE", "FR", "IT", "NL", "AT") else 400), ("source has stopped", g, newest)
    for m in k:
        past = [s.get(f"{int(m[:4]) - i}{m[4:]}") for i in range(1, 6)]; a = sum(past) / 5 if None not in past and int(m[:4]) - 5 >= SAME_SINCE.get(code, 0) else None
        rows.append({"month": m + "-01", "country_code": code, "country": name, "gas_in_store_twh": f"{s[m]:.1f}" if s[m] is not None else "", "five_year_average_twh": f"{a:.1f}" if a is not None else "", "difference_percent": f"{100 * s[m] / a - 100:.1f}" if a and a >= 1 and s[m] is not None else ""})
with open(ROOT / "data" / "monthly.csv", "w", newline="") as f: w = csv.DictWriter(f, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), "rows,", len(GEO), "areas, to", max(x["month"] for x in rows))
