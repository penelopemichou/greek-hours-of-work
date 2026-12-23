"""Step 1: download the public Eurostat data for Greece and save it untouched in data/."""
import json, pathlib, urllib.parse, urllib.request

BASE = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
OUT = pathlib.Path(__file__).parent / "data"
OUT.mkdir(exist_ok=True)

QUERIES = {
    "prices": ("prc_hicp_aind", dict(unit="INX_A_AVG", coicop=[
        "CP0451", "CP041", "CP0722", "CP0111", "CP0121", "CP07222", "CP01113", "CP01211"])),
    "wages": ("nama_10_a10", dict(unit="CP_MEUR", nace_r2="TOTAL", na_item="D11")),
    "hours": ("nama_10_a10_e", dict(unit="THS_HW", nace_r2="TOTAL", na_item="SAL_DC")),
    "labour_cost_index": ("lc_lci_r2_a", dict(unit="I20", nace_r2="B-S", lcstruct="D11")),
}

for name, (table, params) in QUERIES.items():
    query = urllib.parse.urlencode(
        dict(params, geo="EL", sinceTimePeriod=2008, format="JSON", lang="EN"), doseq=True)
    with urllib.request.urlopen(f"{BASE}{table}?{query}", timeout=60) as r:
        raw = r.read()
    d = json.loads(raw)
    (OUT / f"{name}.json").write_bytes(raw)
    print(f"{name}: {table}, {len(d['value'])} values, last updated by Eurostat {d.get('updated')}")
