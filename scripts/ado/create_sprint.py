#!/usr/bin/env python3
"""Create iterations (sprints) and seed backlog in Azure DevOps.

Usage:
  python scripts/ado/create_sprint.py --team "Team A" --start 2025-01-06 --length 2w

Requires env:
  ADO_ORG, ADO_PROJECT, ADO_PAT
"""
import os, sys, argparse, datetime, base64, requests, json

def ado_headers():
    pat = os.environ.get("ADO_PAT")
    if not pat:
        raise SystemExit("Missing ADO_PAT")
    token = base64.b64encode((":"+pat).encode()).decode()
    return {
        "Content-Type": "application/json",
        "Authorization": f"Basic {token}"
    }

def create_iteration(team, name, start_date, finish_date):
    org = os.environ["ADO_ORG"].rstrip('/')
    project = os.environ["ADO_PROJECT"]
    url = f"{org}/{project}/{team}/_apis/work/teamsettings/iterations?api-version=7.1-preview.1"
    payload = {
        "name": name,
        "attributes": {"startDate": start_date, "finishDate": finish_date}
    }
    r = requests.post(url, headers=ado_headers(), data=json.dumps(payload))
    if r.status_code not in (200,201):
        raise SystemExit(f"Failed to create iteration: {r.status_code} {r.text}")
    return r.json()

def parse_args():
    ap = argparse.ArgumentParser()
    ap.add_argument("--team", required=True)
    ap.add_argument("--start", required=True, help="YYYY-MM-DD")
    ap.add_argument("--length", default="2w", help="e.g., 2w or 10d")
    ap.add_argument("--count", type=int, default=6, help="number of consecutive iterations")
    return ap.parse_args()

def main():
    args = parse_args()
    start = datetime.date.fromisoformat(args.start)
    if args.length.endswith("w"):
        delta = datetime.timedelta(weeks=int(args.length[:-1]))
    else:
        delta = datetime.timedelta(days=int(args.length[:-1]))
    for i in range(args.count):
        s = start + i*delta
        f = s + delta - datetime.timedelta(days=1)
        name = f"Sprint {i+1}"
        created = create_iteration(args.team, name, s.isoformat(), f.isoformat())
        print("Created:", created.get("name", name), s, f)

if __name__ == "__main__":
    main()
