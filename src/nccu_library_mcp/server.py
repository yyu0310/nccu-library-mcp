"""NCCU Library MCP: search the NCCU library catalog (Primo) over MCP stdio."""
import logging

from mcp.server.fastmcp import FastMCP

from nccu_library_mcp.library import search

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")  # stderr, stdout is the MCP channel

mcp = FastMCP("NCCU Library MCP")


@mcp.tool()
def search_library(q: str, limit: int = 10, offset: int = 0, sort: str = "rank") -> dict:
    """Search the NCCU (National Chengchi University) library catalog: books, journal
    articles, theses and newspapers. Returns bibliographic records only, not full text.

    q: 3 to 5 words. Every word must match, so long queries return 0 hits. For a
       newspaper headline use 6 to 8 of its words and drop "$" signs and numbers.
    limit: 1 to 50. offset: for paging, e.g. 10 for the second page of 10.
    sort: "rank" (relevance) or "date" (newest first).
    Returns {"total", "docs"}; each doc has title, creator, ispartof (journal or
    newspaper with issue), date, type, source (database), recordid, fulldisplay_url
    (the record page; full text needs the user's own NCCU login) and abstract.

    Usage rules: requests are limited to one per second. The NCCU library forbids
    large-volume, continuous or systematic fetching, so search only what the user
    needs and ask before looping over a long reference list.
    """
    return search(q, limit, offset, sort)


def main():
    """console_script entry point (nccu-library-mcp)."""
    mcp.run()


if __name__ == "__main__":
    main()
