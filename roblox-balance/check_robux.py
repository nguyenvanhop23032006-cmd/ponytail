"""Read-only: show your own Robux balance and this month's Robux totals.

Usage:  ROBLOSECURITY='<your cookie>' python3 check_robux.py
Never sends, spends or transfers Robux. Never prints or saves the cookie.
"""
import json
import os
import sys
import urllib.error
import urllib.request


def get(url, cookie):
    req = urllib.request.Request(url, headers={"Cookie": f".ROBLOSECURITY={cookie}"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)


def main():
    cookie = os.environ.get("ROBLOSECURITY", "").strip()
    if not cookie:
        sys.exit("Set ROBLOSECURITY env var to your own .ROBLOSECURITY cookie.")
    try:
        me = get("https://users.roblox.com/v1/users/authenticated", cookie)
        robux = get("https://economy.roblox.com/v1/user/currency", cookie)["robux"]
        month = get(
            f"https://economy.roblox.com/v2/users/{me['id']}/transaction-totals"
            "?timeFrame=Month&transactionType=summary",
            cookie,
        )
    except urllib.error.HTTPError as e:
        # Don't echo the request: it carries the cookie.
        sys.exit(f"Roblox returned HTTP {e.code}. Cookie expired or wrong?")
    except urllib.error.URLError as e:
        sys.exit(f"Cannot reach Roblox: {e.reason}")
    print(f"User: {me['name']} (id {me['id']})")
    print(f"Robux balance: {robux}")
    print("This month (Roblox's own totals):")
    for k, v in month.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
