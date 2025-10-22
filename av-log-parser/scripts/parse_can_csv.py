#!/usr/bin/env python3
import pandas as pd
import argparse

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--csv', required=True, help='Path to CSV with time, speed_mps, throttle, brake')
    args = ap.parse_args()

    df = pd.read_csv(args.csv)
    print("Loaded rows:", len(df))
    print(df.head())

if __name__ == '__main__':
    main()
