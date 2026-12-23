"""Step 3: draw the chart (chart.svg) from results.json, which exists only if the check passed."""
import json, pathlib
from html import escape

HERE = pathlib.Path(__file__).parent
R = json.loads((HERE / "results.json").read_text())
W, H = 1080, 735
INK, SOFT, GRID, AXIS, BAND = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#d9d9d9"
BLUE, ORANGE = "#257de0", "#f47230"
X0, X1, LO, HI = 230, 1030, -20, 140          # plot edges in pixels, and in %
TOP, ROW = 200, 78
x = lambda v: X0 + (v - LO) / (HI - LO) * (X1 - X0)

def pct(v):
    n = round(v)
    return "0%" if n == 0 else f"{'+' if n > 0 else '−'}{abs(n)}%"

out = []
def text(px, py, s, size=14, fill=INK, weight=400, anchor="start"):
    out.append(f'<text x="{px:.1f}" y="{py:.1f}" font-size="{size}" fill="{fill}" '
               f'font-weight="{weight}" text-anchor="{anchor}" '
               f'stroke="#fff" stroke-width="5" stroke-linejoin="round" paint-order="stroke">{escape(s)}</text>')
def dot(px, py, color):
    out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="7" fill="{color}" stroke="#fff" stroke-width="2"/>')

f_lo, f_hi = map(pct, R["fuel_from_2010"])
NOTES = {
    "Car fuel": ["Fuel was unusually cheap in 2009.", f"From 2010 the rise is only {f_lo} to {f_hi}."],
    "Bread and cereals": ["Broad group: since 2015, bread alone", "has risen more than this group."],
    "Rent": ["No rise in the official average, which follows rents tenants already",
             "pay. Advertised rents rose far more since 2015 (Antonakakis)."],
}

text(40, 48, "Four of five everyday costs take more working time in Greece than in 2009", 25, INK, 650)
text(40, 76, "Change in the working time needed to pay for the same thing, 2025 vs 2009. "
             "Two official pay measures disagree, so each item is a range.", 14.5, SOFT)
dot(47, 109, ORANGE); text(62, 114, "Using hourly labour cost index, wages part (firms with 5+ employees)", 14, SOFT)
dot(537, 109, BLUE); text(552, 114, "Using average hourly pay, national accounts (all employees)", 14, SOFT)

bottom = TOP + ROW * len(R["items"]) - 28
for t in (0, 50, 100):
    out.append(f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{TOP-32}" y2="{bottom}" '
               f'stroke="{SOFT if t == 0 else GRID}" stroke-width="{1.5 if t == 0 else 1}"/>')
    text(x(t), TOP - 42, "Same as 2009" if t == 0 else pct(t), 13, SOFT, anchor="middle")

for i, it in enumerate(R["items"]):
    y = TOP + i * ROW
    a, b = it["pay_a"], it["pay_b"]
    text(40, y + 6, it["name"], 17, INK, 600)
    out.append(f'<rect x="{x(b):.1f}" y="{y-5}" width="{x(a)-x(b):.1f}" height="10" fill="{BAND}"/>')
    dot(x(b), y, ORANGE); dot(x(a), y, BLUE)
    text(x(b) - 12, y + 5, pct(b), 15, INK, 600, "end")
    text(x(a) + 12, y + 5, pct(a), 15, INK, 600)
    for k, line in enumerate(NOTES.get(it["name"], [])):
        text(x(a) + 64, y - 3 + k * 17, line, 13, SOFT)

out.append(f'<line x1="40" x2="{W-40}" y1="{bottom+22}" y2="{bottom+22}" stroke="{AXIS}"/>')
for k, line in enumerate([
    "How to read it: +50% means an average worker must work half as long again as in 2009 to pay for the same thing.",
    "Pay is before tax. Changes in who is employed also move average pay, not only pay rises or cuts.",
    "Car fuel = fuels and lubricants. Not verified: how electricity subsidies enter the price index.",
    "Some pay data are provisional (wages 2024–25, hours 2023–25). The labour cost index leaves out agriculture.",
    "Method: change in price index ÷ change in hourly pay. Source: Eurostat, Greece (prc_hicp_aind, nama_10_a10,",
    "nama_10_a10_e, lc_lci_r2_a), downloaded 23 Dec 2026; own calculations.",
]):
    text(40, bottom + 48 + k * 20, line, 13, SOFT)

(HERE / "chart.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'font-family="system-ui, -apple-system, Segoe UI, sans-serif" role="img" '
    f'aria-label="Range chart of change in working time needed, Greece, 2025 vs 2009">'
    f'<rect width="{W}" height="{H}" fill="#fff"/>{"".join(out)}</svg>\n')
print("Saved chart.svg")
