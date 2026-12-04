import argparse
import json
import sys
import requests

TIMEOUT = 10
HEADERS = {"User-Agent": "Mozilla/5.0 site-checker"}


def read_sites(path="sites.txt"):
    with open(path) as f:
        return [line.strip() for line in f if line.strip() and not line.startswith("#")]


def check(url):
    try:
        r = requests.get(url, timeout=TIMEOUT, headers=HEADERS)
        ms = round(r.elapsed.total_seconds() * 1000)
        return {"url": url, "up": r.status_code < 400, "status": r.status_code, "ms": ms}
    except requests.exceptions.RequestException:
        return {"url": url, "up": False, "status": None, "ms": None}


def main():
    parser = argparse.ArgumentParser(description="Check if websites are up.")
    parser.add_argument("--file", default="sites.txt")
    parser.add_argument("--json", action="store_true", help="print JSON instead of a table")
    args = parser.parse_args()

    results = [check(u) for u in read_sites(args.file)]

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        w = max(len(r["url"]) for r in results) + 3
        print(f"{'SITE':<{w}}{'STATE':<7}{'STATUS':<8}{'TIME (ms)'}")
        print("-" * (w + 24))
        for r in results:
            state = "UP" if r["up"] else "DOWN"
            status = r["status"] if r["status"] is not None else "-"
            ms = r["ms"] if r["ms"] is not None else "-"
            print(f"{r['url']:<{w}}{state:<7}{str(status):<8}{ms}")

    sys.exit(0 if all(r["up"] for r in results) else 1)


if __name__ == "__main__":
    main()