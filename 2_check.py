"""Step 2: compare the fresh download with every number in session-0.md.
Writes results.json only if everything matches; otherwise stops with an error."""
import json, pathlib, sys

HERE = pathlib.Path(__file__).parent
(HERE / "results.json").unlink(missing_ok=True)   # never leave an old result behind


def series(name, **pick):
    """Read one yearly series out of a Eurostat JSON-stat file: {year: value}."""
    d = json.loads((HERE / "data" / f"{name}.json").read_text())
    pos = 0
    for dim, size in zip(d["id"], d["size"]):
        index = d["dimension"][dim]["category"]["index"]
        if dim == "time":
            assert dim == d["id"][-1]
            pos *= size
            return {int(y): d["value"].get(str(pos + i)) for y, i in index.items()}
        pos = pos * size + (index[pick[dim]] if dim in pick else 0)


# ---- numbers copied from session-0.md ----
PRICES = {  # code: 2008, 2009, 2010, 2025
    "CP0451": (60.08, 61.98, 64.96, 134.87),
    "CP041": (116.00, 120.20, 123.14, 113.26),
    "CP0722": (76.29, 69.71, 97.59, 119.89),
    "CP0111": (97.26, 99.27, 99.59, 125.45),
    "CP0121": (90.23, 91.74, 91.15, 157.43),
}
NARROW_2025 = {"CP07222": 119.03, "CP01211": 160.79, "CP01113": 131.27}
PREVIEW = {  # code: name, % with pay A, % with pay B
    "CP0451": ("Electricity", 131, 93),
    "CP0722": ("Car fuel", 82, 53),
    "CP0121": ("Coffee, tea and cocoa", 82, 52),
    "CP0111": ("Bread and cereals", 34, 12),
    "CP041": ("Rent", 0, -16),
}

bad = 0
def check(label, got, expected, decimals):
    global bad
    ok = got is not None and abs(round(got, decimals) - expected) < 1e-9
    bad += not ok
    print(f"{'ok      ' if ok else 'MISMATCH'} {label:<44} notes {expected:>8}   now {got if got is None else round(got, 4)}")

price = {c: series("prices", coicop=c) for c in [*PRICES, *NARROW_2025]}
for code, values in PRICES.items():
    for year, v in zip((2008, 2009, 2010, 2025), values):
        check(f"price {code} {year}", price[code][year], v, 2)
for code, v in NARROW_2025.items():
    check(f"price {code} 2025", price[code][2025], v, 2)
    first = min(y for y, x in price[code].items() if x is not None)
    check(f"price {code} first year", first, 2015, 0)

wages, hours = series("wages"), series("hours")
pay_a = {y: wages[y] * 1e6 / (hours[y] * 1e3) for y in wages}   # euros per hour
pay_b = series("labour_cost_index")
check("pay A 2009 (EUR/hour)", pay_a[2009], 10.27, 2)
check("pay A 2025 (EUR/hour)", pay_a[2025], 9.69, 2)
check("pay A change %", (pay_a[2025] / pay_a[2009] - 1) * 100, -5.7, 1)
check("pay B 2009 (index)", pay_b[2009], 113.8, 1)
check("pay B 2025 (index)", pay_b[2025], 128.2, 1)
check("pay B change %", (pay_b[2025] / pay_b[2009] - 1) * 100, 12.7, 1)

def work_time(code, pay, start, end=2025):
    """% change in working time needed = price change divided by pay change."""
    return ((price[code][end] / price[code][start]) / (pay[end] / pay[start]) - 1) * 100

items = []
for code, (name, a, b) in PREVIEW.items():
    ga, gb = work_time(code, pay_a, 2009), work_time(code, pay_b, 2009)
    check(f"{name}, pay A %", ga, a, 0)
    check(f"{name}, pay B %", gb, b, 0)
    items.append(dict(name=name, code=code, pay_a=ga, pay_b=gb))
fa, fb = work_time("CP0722", pay_a, 2010), work_time("CP0722", pay_b, 2010)
check("Car fuel from 2010, low end %", min(fa, fb), 10, 0)
check("Car fuel from 2010, high end %", max(fa, fb), 33, 0)

if bad:
    sys.exit(f"\nSTOP: {bad} number(s) do not match session-0.md. No chart made.")
(HERE / "results.json").write_text(json.dumps(dict(items=items, fuel_from_2010=[fb, fa]), indent=1))
print("\nEverything matches session-0.md. Saved results.json.")
