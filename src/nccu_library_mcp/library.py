"""NCCU library catalog search through Primo's public REST endpoint.

Endpoint: GET https://nccu.primo.exlibrisgroup.com/primaws/rest/pub/pnxs
- Public, no login, no cookie. Returns bibliographic records only, never full text.
- Covers the library's own holdings (context "L") and Primo Central e-resources
  (context "PC": journal articles, theses, newspapers such as the Financial Times).
- Every word in the query has to match, so 3 to 5 common words work best. Long
  queries and titles with "$" or numbers like "$54.6bn" tend to return 0 hits.
"""
import json
import logging
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

log = logging.getLogger("nccu_library")

API = "https://nccu.primo.exlibrisgroup.com/primaws/rest/pub/pnxs"
FULLDISPLAY = "https://nccu.primo.exlibrisgroup.com/discovery/fulldisplay"
VID = "886NCCU_INST:886NCCU_INST"
MAX_LIMIT = 50
MIN_INTERVAL = 1.0  # seconds between requests to the library server

# ponytail: one process-wide lock, enough for a single user's CLI or MCP session
_lock = threading.Lock()
_last = 0.0


def _throttle() -> None:
    """Wait so two requests from this process are at least MIN_INTERVAL apart."""
    global _last
    with _lock:
        wait = _last + MIN_INTERVAL - time.monotonic()
        if wait > 0:
            log.info("rate limit: sleeping %.2fs", wait)
            time.sleep(wait)
        _last = time.monotonic()


def _first(d: dict, key: str) -> str | None:
    """First value of a pnx list field, with Primo's "$$Q..." subfield markers cut off."""
    v = d.get(key) or [None]
    return v[0].split("$$")[0].strip() if v[0] else None


def _clean(s: str | None) -> str | None:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip() if s else s


def _doc(x: dict) -> dict:
    pnx = x.get("pnx", {})
    di, ad, ctl = pnx.get("display", {}), pnx.get("addata", {}), pnx.get("control", {})
    recordid = _first(ctl, "recordid")
    context = x.get("context") or "PC"
    creators = [c.split("$$")[0].strip() for c in di.get("creator") or ad.get("au") or []]
    return {
        "title": _clean(_first(di, "title") or _first(ad, "atitle") or _first(ad, "btitle")),
        "creator": "; ".join(creators) or None,
        "ispartof": _clean(_first(di, "ispartof") or _first(ad, "jtitle")),
        "date": _first(ad, "date") or _first(pnx.get("search", {}), "creationdate") or _first(di, "creationdate"),
        "type": _first(di, "type"),
        "source": _first(di, "source"),
        "recordid": recordid,
        "fulldisplay_url": (f"{FULLDISPLAY}?docid={urllib.parse.quote(recordid)}&context={context}"
                            f"&vid={VID}&lang=zh-tw") if recordid else None,
        "abstract": _clean(_first(ad, "abstract") or _first(di, "description")),
    }


def search(q: str, limit: int = 10, offset: int = 0, sort: str = "rank") -> dict:
    """Search the NCCU library catalog. Returns {"total", "docs"}.

    q: 3 to 5 English or Chinese words. Drop "$" and numbers from headlines.
    limit: 1 to 50 records per call. offset: skip this many records, for paging.
    sort: "rank" (relevance) or "date" (newest first).
    Each doc has title, creator, ispartof, date, type, source, recordid,
    fulldisplay_url and abstract. Any field can be null.
    """
    q = (q or "").replace(",", " ").strip()  # comma is the API's field separator
    if not q:
        raise ValueError("q is empty")
    limit, offset = int(limit), int(offset)
    if not 1 <= limit <= MAX_LIMIT:
        raise ValueError(f"limit must be 1 to {MAX_LIMIT}, got {limit}")
    if offset < 0:
        raise ValueError(f"offset must be >= 0, got {offset}")
    if sort not in ("rank", "date"):
        raise ValueError(f"sort must be rank or date, got {sort!r}")
    params = {"inst": "886NCCU_INST", "scope": "MyInst_and_CI", "tab": "Everything", "vid": VID,
              "limit": str(limit), "offset": str(offset), "sort": "date_d" if sort == "date" else "rank",
              "q": "any,contains," + q}
    url = API + "?" + urllib.parse.urlencode(params)
    _throttle()
    log.info("GET %s", url)
    req = urllib.request.Request(url, headers={"User-Agent": "nccu-library-mcp (+https://github.com/yyu0310/nccu-library-mcp)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"library server returned HTTP {e.code}") from e
    total = data.get("info", {}).get("total", 0)
    docs = [_doc(x) for x in data.get("docs", [])]
    log.info("  <- total %s, got %d (offset %d)", total, len(docs), offset)
    return {"total": total, "docs": docs}
