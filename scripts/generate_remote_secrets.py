#!/usr/bin/env python3
"""Print fresh secrets for the hosted deployment (nothing is written to disk).

Usage:
    python3 scripts/generate_remote_secrets.py alice bob carol

Copy the output into the Vercel project's environment variables. Names are the labels that
appear in usage logs; each person gets their own access code, so one person can be removed
without affecting the others.
"""

import re
import secrets
import sys

NAME = re.compile(r"^[A-Za-z0-9._-]{1,40}$")


def main(names: list[str]) -> int:
    bad = [n for n in names if not NAME.match(n)]
    if bad:
        print(f"invalid name(s): {', '.join(bad)} (use letters, digits, . _ -; max 40 characters)", file=sys.stderr)
        return 2
    if not names:
        print("usage: generate_remote_secrets.py NAME [NAME ...]", file=sys.stderr)
        return 2
    print(f"G2B_AUTH_SECRET={secrets.token_urlsafe(48)}")
    print("G2B_ACCESS_CODES=" + ",".join(f"{name}:{secrets.token_urlsafe(18)}" for name in names))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
