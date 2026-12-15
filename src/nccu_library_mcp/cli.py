"""nccu-library: search the NCCU library catalog from a shell.

  nccu-library search "Comcast Disney hostile bid" --limit 3
  nccu-library search "audit quality spillover" --sort date --json
"""
import argparse
import json
import logging
import sys

from nccu_library_mcp.library import MAX_LIMIT, search


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="nccu-library", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="keyword search, 3 to 5 words work best")
    s.add_argument("q")
    s.add_argument("--limit", type=int, default=10, help=f"1 to {MAX_LIMIT}, default 10")
    s.add_argument("--offset", type=int, default=0, help="skip this many records, for paging")
    s.add_argument("--sort", choices=["rank", "date"], default="rank")
    s.add_argument("--json", action="store_true", help="print the raw result as JSON")
    s.add_argument("-v", "--verbose", action="store_true", help="print request logs to stderr")
    a = p.parse_args(argv)
    logging.basicConfig(level=logging.INFO if a.verbose else logging.WARNING, format="%(message)s")
    try:
        res = search(a.q, a.limit, a.offset, a.sort)
    except (ValueError, RuntimeError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
        return 0
    print(f"{res['total']} hits, showing {len(res['docs'])} (offset {a.offset}, sort {a.sort})")
    for i, d in enumerate(res["docs"], a.offset + 1):
        print(f"{i}. {d['title'] or '-'}\n   {d['creator'] or '-'} | {d['ispartof'] or '-'} | {d['date'] or '-'}"
              f" | {d['type'] or '-'} | {d['source'] or '-'}\n   {d['fulldisplay_url'] or '-'}")
    if res["total"] == 0:
        print("No hits. Try 3 to 5 common words, and drop $ signs and numbers.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
