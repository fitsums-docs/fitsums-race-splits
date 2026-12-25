#!/usr/bin/env python3
"""Compute running race pace and cumulative split table for 5K, 10K, Half, and Marathon."""
import argparse, json

DIST_KM = {"5k": 5.0, "10k": 10.0, "half": 21.0975, "marathon": 42.195}

def fmt_time(sec: float) -> str:
    sec = int(round(sec))
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"

def calc_splits(race: str, goal_min: float) -> dict:
    km = DIST_KM[race]
    sec_per_km = (goal_min * 60.0) / km
    sec_per_mi = sec_per_km * 1.609344
    splits = {f"km_{k}": fmt_time(sec_per_km * k) for k in [1, 5, 10, 15, 20, 21.1, 30, 40] if k <= km}
    splits["finish"] = fmt_time(goal_min * 60.0)
    return {"race": race, "pace_per_km": fmt_time(sec_per_km), "pace_per_mi": fmt_time(sec_per_mi), "splits": splits}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--race", choices=list(DIST_KM), default="half")
    ap.add_argument("--minutes", type=float, default=100.0)
    a = ap.parse_args()
    print(json.dumps(calc_splits(a.race, a.minutes), indent=2))
