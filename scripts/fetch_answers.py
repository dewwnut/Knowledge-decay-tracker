#!/usr/bin/env python
from __future__ import annotations

import argparse, json, os
from pathlib import Path
from tqdm import tqdm
from kdt.so_client import SOClient
from kdt.utils import days_ago_ts

def main():
    parser = argparse.ArgumentParser(description="Fetch Stack Overflow answers for a tag and save as JSONL.")
    parser.add_argument("--tag", required=True, help="Stack Overflow tag, e.g., pandas")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--days", type=int, help="Lookback window in days from now (e.g., 365)")
    group.add_argument("--from_ts", type=int, help="UNIX epoch seconds start time")
    parser.add_argument("--to_ts", type=int, default=None, help="UNIX epoch seconds end time (default: now)")
    parser.add_argument("--out", required=True, help="Output JSONL path (e.g., data/raw/pandas.jsonl)")
    parser.add_argument("--max_pages", type=int, default=None, help="Max pages to fetch (safety limit)")
    parser.add_argument("--sleep", type=float, default=None, help="Seconds to sleep between requests")
    args = parser.parse_args()

    from_ts = args.from_ts if args.from_ts else days_ago_ts(args.days)
    to_ts = args.to_ts

    client = SOClient(sleep=args.sleep)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    count = 0
    with out_path.open("w", encoding="utf-8") as f:
        for ans in tqdm(client.iter_answers(tag=args.tag, fromdate=from_ts, todate=to_ts, max_pages=args.max_pages)):
            print(ans)   # <- add this to see what’s coming in
            f.write(json.dumps(ans) + "\n")

            count += 1

    print(f"Saved {count} answers → {out_path}")

if __name__ == "__main__":
    main()
    
    


