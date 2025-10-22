#!/usr/bin/env python3
import argparse, pandas as pd, cantools, binascii
from io import BytesIO

def hex_bytes(s):
    return bytes(int(x,16) for x in s.strip().split())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dbc', required=True)
    ap.add_argument('--csv', required=True)
    args = ap.parse_args()

    db = cantools.database.load_file(args.dbc)
    df = pd.read_csv(args.csv)

    decoded = []
    for _, row in df.iterrows():
        arb = int(str(row['arbitration_id']), 16) if isinstance(row['arbitration_id'], str) else int(row['arbitration_id'])
        msg = db.get_message_by_frame_id(arb)
        if msg is None:
            continue
        data = hex_bytes(row['data_hex'])
        sigs = msg.decode(data)
        sigs['timestamp'] = row['timestamp']
        decoded.append(sigs)

    out = pd.DataFrame(decoded)
    print(out.head())
    print("\nSummary:")
    print(out.describe())

if __name__ == '__main__':
    main()
