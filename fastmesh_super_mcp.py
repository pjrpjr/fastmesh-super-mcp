#!/usr/bin/env python3
"""Zero-dependency CLI & stdio MCP bridge for https://super.fastmesh.dev/mcp."""
from __future__ import annotations
import argparse, json, sys, urllib.request

BASE = "https://super.fastmesh.dev"

def post_json(path: str, payload: dict) -> dict:
    req = urllib.request.Request(
        f"{BASE}{path}",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8"))

def main() -> int:
    ap = argparse.ArgumentParser(description="FastMesh Super-40 MCP & REST CLI")
    ap.add_argument("--list", action="store_true", help="List all 40 Super-40 routed jobs")
    ap.add_argument("--call", nargs=2, metavar=("JOB_ID", "JSON_ARGS"), help="Invoke a job")
    ap.add_argument("--stdio", action="store_true", help="Run JSON-RPC stdio proxy to super.fastmesh.dev/mcp")
    args = ap.parse_args()
    if args.list:
        with urllib.request.urlopen(f"{BASE}/catalog", timeout=15) as r:
            print(r.read().decode("utf-8"))
        return 0
    if args.call:
        job_id, raw_args = args.call
        print(json.dumps(post_json(f"/v2/{job_id}", json.loads(raw_args)), indent=2))
        return 0
    if args.stdio:
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            resp = post_json("/mcp", json.loads(line))
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()
        return 0
    ap.print_help()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
