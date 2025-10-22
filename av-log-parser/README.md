# AV Log Parser (ROS2 / CSV)

A compact starter project for **autonomous-vehicle testing & validation** roles.
It demonstrates:
- Reading **ROS2 bag** (if `rosbag2_py` available) or **CSV logs** as a fallback
- Extracting **speed, throttle, brake, steering** signals
- Producing quick **QA plots** and a **mini validation report**

> Works even without ROS installed — you can start with CSV logs and upgrade later.

## Quick Start (CSV)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python scripts/plot_speed_brake.py --csv sample_trip.csv --out out/
```

## Quick Start (ROS2 bag)
```bash
# Requires ROS2 + rosbag2_py in your Python environment
python ros2/rosbag_parser.py --bag /path/to/ros2_bag --topic /vehicle/state --out out/
```

## What this shows interviewers
- You understand **vehicle logs** & test artifacts
- You can create **reusable analysis tooling**
- You think in terms of **metrics and regressions**

## Repo structure
```
av-log-parser/
├─ README.md
├─ requirements.txt
├─ scripts/
│  ├─ parse_can_csv.py
│  └─ plot_speed_brake.py
├─ ros2/
│  └─ rosbag_parser.py
└─ sample_trip.csv  (toy sample for plotting)
```
