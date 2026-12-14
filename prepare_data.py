"""
prepare_data.py  –  run this once before the notebook.

Why: since November 2025 the monthly files contain ALL ~5,000 stations in Germany
(about 350 MB per month). The older files only have the ~100 biggest stations.
To compare the years fairly, I keep:
  - the 105 big stations that are in every month, and
  - every S-Bahn/train station inside Hamburg (for the Hamburg zoom-in).
I also keep only the columns I need. The small files go to the data/ folder.

How to use:
  1. Put the downloaded files (data-YYYY-MM.parquet) in a folder, e.g. raw_data/
  2. python prepare_data.py raw_data
"""
import glob
import os
import sys

import pandas as pd

from stations import STATIONS_BY_STATE, HAMBURG_DISTRICTS

RAW_FOLDER = sys.argv[1] if len(sys.argv) > 1 else 'raw_data'
OUT_FOLDER = 'data'

COLUMNS = ['station_name', 'train_type', 'train_number', 'line_number',
           'final_destination_station', 'delay_in_min', 'time',
           'arrival_is_canceled', 'departure_is_canceled']

big_stations = [s for stations in STATIONS_BY_STATE.values() for s in stations]
hamburg_stations = [s for stations in HAMBURG_DISTRICTS.values() for s in stations]
keep = sorted(set(big_stations + hamburg_stations))
os.makedirs(OUT_FOLDER, exist_ok=True)

for path in sorted(glob.glob(os.path.join(RAW_FOLDER, 'data-*.parquet'))):
    # read only the stations and the columns I need (the filter makes it fast)
    month = pd.read_parquet(path, columns=COLUMNS, filters=[('station_name', 'in', keep)])
    out = os.path.join(OUT_FOLDER, os.path.basename(path))
    month.to_parquet(out, index=False)
    print(f'{os.path.basename(path)}: kept {month["station_name"].nunique():>3} stations, {len(month):>9,} rows')
