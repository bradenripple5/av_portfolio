# CAN Bus Starter (cantools + python-can)

Learn the basics quickly:
- Decode CAN frames using a sample **DBC** file
- Parse frames from CSV (simulated) and compute basic metrics

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python decode_can.py --dbc sample.dbc --csv sample_frames.csv
```

## What this shows
- You can work with **vehicle data** (J1939-style)
- You can decode signals and produce **useful summaries**
