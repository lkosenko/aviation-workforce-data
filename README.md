# Aviation Workforce in Data ✈️📊

A series of short, data-driven analyses on the big people questions in aviation: **how many people the industry will need, why crew leave, how rosters and rotations shape the job, and what it all costs airlines.**

I'm Yelizaveta, former Qatar Airways cabin crew (≈500 flights, ≈3,000 hours) and now an MSc student in **People Analytics & Human-Centric Management at UCL School of Management**. This repo holds the data, code and charts behind my LinkedIn posts.

## Series

| # | Question | Data | Chart | Post |
|---|---|---|---|---|
| 01 | How many new cabin crew will the world need, and where? | Boeing PTO 2025 & 2026 | [chart](charts/01_cabin_crew_by_region.png) | [draft](posts/01_cabin_crew_demand.md) |
| 02 | Why do cabin crew leave? The 2-year contract cliff in the Gulf | *planned* | | |
| 03 | Rosters, rotations & fatigue: what the rules allow | *planned* | | |
| 04 | What does one crew member leaving cost an airline? | *planned* | | |
| 05 | What should airline HR do about it? | *planned* | | |

### 01 · ~140 new cabin crew every day

![Cabin crew demand by region](charts/01_cabin_crew_by_region.png)

- Boeing forecasts **1,023,000 new cabin crew** needed in 2026–2045, about **51,000 a year (~140 a day)**.
- Cabin crew are **42%** of all new aviation personnel, more than pilots (674k) or technicians (728k).
- **Eurasia** (249k), **North America** (191k) and **China** (171k) need the most; the **Middle East** needs ~104k (≈10%).
- Forecast for cabin crew rose by **+23,000** vs the 2025 outlook.

## Repo structure

```
data/      raw data (CSV) + data/README.md with sources
src/       one Python script per post
charts/    exported charts (LinkedIn 1080×1350)
posts/     post drafts + fact-check notes
```

## Reproduce

```bash
pip install -r requirements.txt
python src/01_cabin_crew_demand.py
```

## Notes on method

- Only primary sources (manufacturers, regulators, statistics offices, airline reports, peer-reviewed research). No unsourced "statistics" aggregator sites.
- Forecasts are forecasts: Boeing's numbers depend on its fleet and utilisation assumptions.
- All views are my own.
