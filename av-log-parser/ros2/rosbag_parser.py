#!/usr/bin/env python3
import argparse, os
import pandas as pd

def try_import_rosbag():
    try:
        import rosbag2_py  # type: ignore
        return rosbag2_py
    except Exception as e:
        return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bag', required=True, help='Path to ROS2 bag directory')
    ap.add_argument('--topic', required=True, help='Topic to extract (e.g., /vehicle/state)')
    ap.add_argument('--out', default='out', help='Output directory')
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)

    rosbag2_py = try_import_rosbag()
    if rosbag2_py is None:
        print("rosbag2_py not available. Please run CSV mode or install ROS2 Python bindings.")
        return

    # NOTE: Minimal scaffold – actual deserialization will depend on your message types.
    print("ROS2 parsing scaffold ready. Implement message deserialization for your topic type.")
    # Save a placeholder CSV
    pd.DataFrame({'time':[0,1,2], 'speed_mps':[0.0, 3.2, 7.1], 'throttle':[0.0, 0.2, 0.4], 'brake':[0.0, 0.0, 0.1]}).to_csv(os.path.join(args.out,'from_bag.csv'), index=False)
    print("Wrote example CSV to", os.path.join(args.out,'from_bag.csv'))

if __name__ == '__main__':
    main()
