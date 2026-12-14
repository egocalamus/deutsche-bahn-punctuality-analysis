# 🚆 Is Deutsche Bahn Getting Worse?

**29 months of train data (July 2024 – November 2026): years, seasons, regions of Germany and a zoom into Hamburg.**

Final project for the **Data Analytics** course at the [ReDI School of Digital Integration](https://www.redi-school.org/), Hamburg (December 2026).
Author: **Cüneyd Hamza Ağma**

![Monthly on-time share by train type](figures/01_monthly_trend.png)

## Questions
1. **Years:** Is punctuality getting worse from year to year?
2. **Seasons:** Is winter really the worst time for trains?
3. **Regions:** Which parts of Germany have the most delays, and where did it get worse?
4. **Hamburg:** Which districts and S-Bahn lines are the most reliable, and at what time of day?
5. **Recommendations:** What should a company in Hamburg change in its travel policy?

## Key findings

| Question | Finding |
|---|---|
| Years | ICE/IC stops on time fell from **57.4% to 53.0%** (Dec 2024 – Nov 2025 vs. Dec 2025 – Nov 2026). The mean delay rose from 11.6 to 13.4 minutes, and stops more than 1 hour late went from 3.3% to 4.2%. Welch t-test: **p < 0.001**. |
| Data check | The monthly values follow the official DB punctuality figures closely (**r = 0.97**). |
| Seasons | **Not winter:** summer and autumn (≈51% on time) are worse than winter and spring (≈59%). Summer 2026 was the worst season of all (48%). |
| Regions | **North Rhine-Westphalia** is the weak spot (40% on time). In Hagen only 1 in 5 ICE/IC stops was on time. The biggest drops were in the East (Saxony-Anhalt −16 points). |
| Hamburg | S-Bahn 90% on time. **Bergedorf and the S2** are the most reliable, **Harburg and the S3** the weakest. The **evening rush hour** (16–19 h, 84%) is worse than the morning rush (90%). |

| | |
|---|---|
| ![Seasons](figures/03_seasons.png) | ![Federal states](figures/04_states.png) |
| ![t-test](figures/07_ttest_delay_groups.png) | ![Hamburg](figures/05_hamburg_districts.png) |

## Data
- **Source:** [Deutsche Bahn Data](https://huggingface.co/datasets/piebro/deutsche-bahn-data) by piebro on Hugging Face, collected from the public Deutsche Bahn timetable API. License: **CC BY 4.0**.
- **One row = one train stop** at one station (station, train type, delay in minutes, time, cancelled or not).
- **29 monthly files**, about **60 million train stops** at the stations used in this project.
- Until October 2025 the files cover about 100 major stations; since November 2025 they cover all ~5,200 stations. To compare fairly, the analysis uses the **same 105 major stations in every month**, plus 55 S-Bahn stations in Hamburg.
- "On time" = less than 6 minutes late (the official DB rule). Cancelled stops are counted separately.

The data is **not included** in this repository (about 5.6 GB raw, 460 MB after preparation).

## How to run
1. Download the monthly files `data-2024-07.parquet` … `data-2026-11.parquet` from
   [`monthly_processed_data/`](https://huggingface.co/datasets/piebro/deutsche-bahn-data/tree/main/monthly_processed_data) into a folder `raw_data/`.
2. Install the packages: `pip install -r requirements.txt`
3. Make the files smaller (keeps only the stations and columns that are needed):
   `python prepare_data.py raw_data` → writes the files to `data/`
4. Open and run `DB_Delays_2024_to_2026.ipynb` (needs about 2 GB of RAM).

## Repository structure
```
├── DB_Delays_2024_to_2026.ipynb   # the full analysis (cleaning, exploration, 5 questions, conclusion)
├── prepare_data.py                # reduces the raw monthly files to the needed stations and columns
├── stations.py                    # 105 stations by federal state, Hamburg stations by district
├── figures/                       # charts created by the notebook
├── presentation/                  # final presentation (PDF)
└── requirements.txt
```

## Methods & tools
Python · pandas (groupby, pivot_table, merge, pd.cut, category dtype) · Matplotlib · SciPy (Welch t-test)

## Challenges & learnings
- **60 million rows:** cleaning each month while loading, `category` data types with the same categories for every month, and a small summary table made with `groupby`.
- **Data format change:** since November 2025 the files contain every station (350 MB per month), so `prepare_data.py` filters them first.
- **A sneaky bug:** storing delays as `int16` made the sums overflow and produced negative percentages. Lesson: always check whether results make sense.
- **Fair comparisons:** the same stations in every month, and two full 12-month periods that include all four seasons.

## Limitations
- Delays are measured at every stop of the stations used, not only at the final destination, so the values are 2–6 points lower than the official DB figures (the trend matches).
- The data collector has some gaps in 2026 (for example 102 missing hours in July 2026).
- Possible causes (construction work, heat, line closures) are hypotheses and were not tested with additional data.
