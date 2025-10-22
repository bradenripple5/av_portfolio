#!/usr/bin/env python3
import pandas as pd
import argparse
import os
import matplotlib.pyplot as plt

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--csv', required=True, help='CSV with columns: time, speed_mps, throttle, brake')
    ap.add_argument('--out', default='out', help='Output directory')
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    df = pd.read_csv(args.csv)

    # Basic QA
    assert {'time','speed_mps','throttle','brake'}.issubset(df.columns), "CSV missing required columns"

    # Plot speed
    plt.figure()
    plt.plot(df['time'], df['speed_mps'])
    plt.title('Vehicle Speed vs Time')
    plt.xlabel('time (s)')
    plt.ylabel('speed (m/s)')
    plt.tight_layout()
    plt.savefig(os.path.join(args.out, 'speed.png'))
    plt.close()

    # Plot throttle/brake
    plt.figure()
    plt.plot(df['time'], df['throttle'], label='throttle')
    plt.plot(df['time'], df['brake'], label='brake')
    plt.title('Throttle & Brake vs Time')
    plt.xlabel('time (s)')
    plt.ylabel('percent')
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(args.out, 'actuation.png'))
    plt.close()

    # Simple metrics
    max_speed = df['speed_mps'].max()
    mean_speed = df['speed_mps'].mean()
    harsh_brakes = (df['brake'] > 0.7).sum()

    with open(os.path.join(args.out, 'mini_report.md'), 'w') as f:
        f.write(f"# Mini Validation Report\n\n")
        f.write(f"- Max speed: {max_speed:.2f} m/s\n")
        f.write(f"- Mean speed: {mean_speed:.2f} m/s\n")
        f.write(f"- Harsh brake events (>70%): {harsh_brakes}\n")

    print("Wrote plots and mini_report.md to", args.out)

if __name__ == '__main__':
    main()
