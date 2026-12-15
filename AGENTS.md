# AGENTS.md: NCCU Library MCP

Context for AI assistants working on this repo.

## What this is

A CLI and a local stdio MCP server over one function, `library.search()`, that
queries the NCCU library's public Primo endpoint
`https://nccu.primo.exlibrisgroup.com/primaws/rest/pub/pnxs`. The endpoint is
public and requests carry no login or cookies. It returns bibliographic records.
Full text needs the user's own NCCU login.

## Layout

- `src/nccu_library_mcp/library.py`: `search(q, limit, offset, sort) -> {"total", "docs"}`, the rate limit, and pnx-to-record mapping. Standard library only.
- `src/nccu_library_mcp/cli.py`: `nccu-library search ...`, human-readable by default, `--json` for raw records.
- `src/nccu_library_mcp/server.py`: FastMCP entry `main()`, one tool `search_library`.
- `skills/nccu-library/SKILL.md`: Claude Code skill that teaches the agent to use the CLI.
- `tests/test_library.py`: live tests, need network.
- `docs/make_demo.py`: regenerates `docs/demo.png` from a real CLI run.
- `docs/web-search.png`: the same search on the library website, a logged-out screenshot of the Primo results page taken with puppeteer-core, cropped after the third result. Retake it together with `demo.png` so the hit counts match.

## Run / test

```bash
uv venv && uv pip install -e ".[test]"
.venv/bin/pytest tests
```

## Gotchas: keep these

- **All words must match.** 3 to 5 words work. 6 or more often return 0 hits, newspaper headlines aside.
- **`$` and numbers in headlines return 0 hits.** "Comcast launches $54.6bn hostile bid for Disney" returns no hits. Search the same words with "$54.6bn" removed.
- **Comma is the API's field separator** in `q=any,contains,<words>`. `search()` replaces commas in the query with spaces.
- **Use each record's own `context`** for `fulldisplay_url`: `L` for local holdings, whose recordid starts with `alma`, and `PC` for Primo Central e-resources, whose recordid starts with `cdi_`. Don't hardcode `PC`.
- **pnx fields are lists** and can carry `$$Q...` subfield markers. `_first()` takes the first value and cuts the markers.
- **Rate limit**: `MIN_INTERVAL = 1.0` seconds between requests in one process. The library's rules forbid systematic bulk fetching, so don't lower it.
- **Keep `mcp<2` pinned.** mcp 2.x moved `FastMCP`, and the import in `server.py` would fail at startup.
- **Tool docstring is the MCP tool description.** Don't build it by string concatenation, that silently sets `__doc__` to None.
