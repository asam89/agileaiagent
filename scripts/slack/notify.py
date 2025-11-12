#!/usr/bin/env python3
import os, argparse, json, urllib.request

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--message", required=True)
    args = ap.parse_args()
    url = os.environ.get("SLACK_WEBHOOK_URL")
    if not url:
        raise SystemExit("Missing SLACK_WEBHOOK_URL")
    data = json.dumps({"text": args.message}).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        print("Slack response:", r.status)

if __name__ == "__main__":
    main()
