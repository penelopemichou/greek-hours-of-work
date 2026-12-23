"""Step 4: a simple phone chart in minutes (chart_simple.svg). Stops if the minutes are not as expected."""
import json, pathlib, sys
from html import escape

HERE = pathlib.Path(__file__).parent
items = json.loads((HERE / "results.json").read_text())["items"]      # unrounded % changes

EXPECTED = {"Electricity": (116, 138), "Car fuel": (92, 109), "Coffee, tea and cocoa": (91, 109),
            "Bread and cereals": (67, 80), "Rent": (50, 60)}
bad = False
for it in items:
    it["lo"], it["hi"] = sorted(60 * (1 + it[k] / 100) for k in ("pay_a", "pay_b"))
    got = (round(it["lo"]), round(it["hi"]))
    ok = got == EXPECTED[it["name"]]
    bad |= not ok
    print("ok      " if ok else "MISMATCH", it["name"], got, f"unrounded {it['lo']:.2f} to {it['hi']:.2f}")
if bad:
    sys.exit("STOP: minutes differ from the expected ones. No chart made.")

W, H, M = 1080, 1350, 70
BG, CARD, INK, SOFT = "#FBF5EA", "#FFFFFF", "#22302E", "#5F6764"
BASE, EXTRA, RANGE = "#D8CDB9", "#C9502E", "#F0AE97"      # 2009 time, extra time now, "somewhere in here"
X0, X1 = 100, W - 100
x = lambda minutes: X0 + minutes / 140 * (X1 - X0)         # the scale starts at 0 minutes
NOTES = {"Car fuel": "Fuel was unusually cheap in 2009",
         "Rent": "Rents people already pay. New leases rose far more since 2015"}
ICONS = {  # simple drawings on a 48 x 48 grid
    "Electricity": '<path d="M27 5 12 27h10l-3 16 17-23H25z" fill="#fff"/>',
    "Car fuel": '<path d="M12 41V11a3 3 0 0 1 3-3h13a3 3 0 0 1 3 3v30zM9 41h25" fill="#fff" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
                '<rect x="16" y="13" width="11" height="9" rx="1.5" fill="#C9502E"/>'
                '<path d="M31 25h3a2 2 0 0 1 2 2v6a3 3 0 0 0 6 0V19l-6-6" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
    "Coffee, tea and cocoa": '<path d="M9 19h25v11a10 10 0 0 1-10 10h-5A10 10 0 0 1 9 30z" fill="#fff"/>'
                '<path d="M34 22h3a5 5 0 0 1 0 11h-4M17 13c-2-3 2-4 0-8M26 13c-2-3 2-4 0-8" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>',
    "Bread and cereals": '<path d="M13 40V24a8 8 0 0 1 0-15h22a8 8 0 0 1 0 15v16z" fill="#fff"/>'
                '<path d="M20 18v5M28 18v5" stroke="#C9502E" stroke-width="3" stroke-linecap="round"/>',
    "Rent": '<path d="M24 7 6 23h5v17h26V23h5z" fill="#fff" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>'
            '<rect x="20" y="27" width="8" height="13" rx="1" fill="#C9502E"/>',
}
out = []
def text(px, py, s, size, fill=INK, weight=400, anchor="start"):
    out.append(f'<text x="{px:.1f}" y="{py:.1f}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
               f'text-anchor="{anchor}">{escape(s)}</text>')
def rect(a, b, y, h, fill):
    out.append(f'<rect x="{a:.1f}" y="{y}" width="{b-a:.1f}" height="{h}" fill="{fill}"/>')

text(M, 100, "60 minutes of work in Greece", 60, INK, 800)
text(M, 174, "in 2009. How long now?", 60, INK, 800)
out[-1] = out[-1].replace("How long now?", f'<tspan fill="{EXTRA}">How long now?</tspan>')

# small key
KY = 236
for px, col, label in ((M, BASE, "Time in 2009"), (330, EXTRA, "Extra time now"), (622, RANGE, "Possible range")):
    out.append(f'<rect x="{px}" y="{KY-21}" width="26" height="26" rx="7" fill="{col}"/>')
    text(px + 37, KY, label, 25, SOFT, 500)

TOP, ROW, BH = 268, 188, 36
for i, it in enumerate(items):
    y = TOP + i * ROW
    out.append(f'<rect x="{M-20}" y="{y}" width="{W-2*M+40}" height="{ROW-14}" rx="24" fill="{CARD}"/>')
    out.append(f'<circle cx="{X0+26}" cy="{y+47}" r="30" fill="{EXTRA}"/>'
               f'<g transform="translate({X0+8},{y+29}) scale(.75)">{ICONS[it["name"]]}</g>')
    text(X0 + 74, y + 59, it["name"], 36, INK, 700)
    text(X1, y + 63, f'{it["lo"]:.0f}–{it["hi"]:.0f} min', 48, INK, 800, "end")
    by = y + 88
    out.append(f'<clipPath id="c{i}"><rect x="{X0}" y="{by}" width="{x(it["hi"])-X0:.1f}" height="{BH}" rx="10"/></clipPath><g clip-path="url(#c{i})">')
    rect(X0, x(min(60, it["lo"])), by, BH, BASE)
    if it["lo"] > 60:
        rect(x(60), x(it["lo"]), by, BH, EXTRA)
    rect(x(it["lo"]), x(it["hi"]), by, BH, RANGE)
    out.append("</g>")
    out.append(f'<line x1="{x(60):.1f}" x2="{x(60):.1f}" y1="{by-8}" y2="{by+BH+8}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    if it["name"] in NOTES:
        text(x(60) + 16 if it["name"] == "Car fuel" else X0, by + BH + 34, NOTES[it["name"]], 25, SOFT, 500)
    if i == 0:
        text(x(60), by + BH + 36, "60 min in 2009", 25, INK, 700, "middle")

text(M, 1262, "2025 vs 2009, average hourly pay before tax. A range, because two", 25, SOFT)
text(M, 1294, "official pay measures disagree. Source: Eurostat, own calculations.", 25, SOFT)
(HERE / "chart_simple.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'font-family="Inter, system-ui, -apple-system, Segoe UI, sans-serif"><rect width="{W}" height="{H}" fill="{BG}"/>'
    f'{"".join(out)}</svg>\n')
print("Saved chart_simple.svg")
