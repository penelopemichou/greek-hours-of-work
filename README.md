# Greek hours of work

**How much work do everyday things cost in Greece now, compared with 2009?**

## The answer

Four of five everyday costs take more working time than in 2009. Rent shows no rise in the official average, but that average says little about new leases (see [Limits](#limits)).

If something took 60 minutes of work in 2009, this is how long it took in 2025:

| Item | Minutes in 2025 | Change |
|---|---|---|
| Electricity | 116–138 | +93% to +131% |
| Car fuel | 92–109 | +53% to +82% |
| Coffee, tea and cocoa | 91–109 | +52% to +82% |
| Bread and cereals | 67–80 | +12% to +34% |
| Rent | 50–60 | −16% to 0% |

Each result is a range because two official measures of hourly pay disagree.

![What 60 minutes of work in Greece in 2009 became in 2025, for five everyday costs](chart_simple.png)

The same results as percentages, with both pay measures shown:

![Change in working time needed, 2025 vs 2009, with two pay measures](chart.png)

## Method

Change in working time = change in price ÷ change in hourly pay.

If prices rise faster than pay, the same thing takes more work. The result shows how working time changed, not what anything costs in euros.

All data are for Greece, from Eurostat, downloaded on 23 December 2026.

| What | Eurostat table | Series |
|---|---|---|
| Prices | `prc_hicp_aind` | yearly average index: electricity CP0451, fuels and lubricants CP0722, coffee, tea and cocoa CP0121, bread and cereals CP0111, rent CP041 |
| Pay, measure 1 | `nama_10_a10` and `nama_10_a10_e` | total wages and salaries ÷ total hours worked by employees |
| Pay, measure 2 | `lc_lci_r2_a` | labour cost index, wages part |

From 2009 to 2025, hourly pay fell 5.7% on measure 1 and rose 12.7% on measure 2. That gap is why the results are ranges.

## Limits

- **Rent.** The official index follows the rents tenants already pay, not the rents asked for new leases. Advertised rents rose 82% in 2015–2025, against 13% for the index (Antonakakis, "Which Rent?", [SSRN 7190018](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7190018)). So this result does not mean that renting got easier.
- **Car fuel.** Fuel was unusually cheap in 2009. Counted from 2010, the rise is only +10% to +33%.
- **Broad groups.** Separate Eurostat series for petrol, bread and coffee start only in 2015, so I use wider groups. Since 2015, bread alone has risen more than bread and cereals together.
- **Electricity.** I have not verified how electricity subsidies enter the price index.
- **Pay is before tax.** Average pay also moves when the mix of people in work changes, not only when people get a rise or a cut.
- **The two pay measures cover different people.** Measure 1 covers all employees. Measure 2 covers firms with 5 or more employees and leaves out agriculture.
- **Some pay data are provisional:** wages for 2024–25 and hours for 2023–25.

## Run it yourself

You need Python 3 and an internet connection. There is nothing else to install. Run the scripts in this order:

```bash
python3 1_download.py
python3 2_check.py
python3 3_chart.py
python3 4_chart_simple.py
```

1. `1_download.py` downloads the Eurostat data into a `data` folder.
2. `2_check.py` compares the data with the figures I recorded at the start, then saves `results.json`. It stops if anything differs, so it may stop after Eurostat revises its data. Its messages mention `session-0.md`, my working notes, which are not in this repository. You don't need them, because the figures are inside the script.
3. `3_chart.py` draws `chart.svg`.
4. `4_chart_simple.py` draws `chart_simple.svg`.

The PNG images were exported from the SVG files separately. `chart_simple.svg` looks best with the Inter font installed.

## Credits

Data: Eurostat. Advertised rents compared with the official index: Antonakakis, "Which Rent?", SSRN 7190018. Calculations and charts: Penelope Michou, with help from Claude.
