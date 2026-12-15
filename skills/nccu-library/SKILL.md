---
name: nccu-library
description: Search the library catalog of NCCU, 國立政治大學 or 政大, live with the nccu-library CLI. Books, journal articles, theses, and newspaper archives like the Financial Times. Use when the user asks whether 政大圖書館 has a book or paper, wants to check what's published on a thesis topic, such as 查撞題 or 文獻回顧, needs to verify a reference's journal, volume or date, or is looking for a newspaper article from a clipping.
---

# NCCU library search

Every query hits the NCCU library's public Primo search live. Results are
bibliographic records. Full text needs the user's own NCCU login.

## Setup check, once per session

Run `command -v nccu-library || ls ~/.local/bin/nccu-library`.

- Found on PATH: use `nccu-library`.
- Only in `~/.local/bin`: call it by that full path.
- Missing: install with `uv tool install git+https://github.com/yyu0310/nccu-library-mcp`. If `uv` is missing too, install it first with `curl -LsSf https://astral.sh/uv/install.sh | sh`, then rerun with `~/.local/bin/uv`.

## How to call

`nccu-library search "<words>" [--limit N] [--offset N] [--sort rank|date] [--json]`

- `--json` gives every field: title, creator, ispartof, date, type, source, recordid, fulldisplay_url, abstract. Use it when you need to filter or read abstracts.
- `--limit` is 1 to 50. Page with `--offset`.
- Exit code 1 means the search failed, from bad parameters or a network error. Exit code 2 means wrong command-line usage. The reason is on stderr.

## Wording a search

- Use 3 to 5 words. Every word has to match, so long queries return 0 hits. If you get 0, drop words and try a few different sets.
- For a known paper, use 4 to 6 distinctive words from its title.
- For a newspaper headline, use 6 to 8 of its words and drop `$` signs and numbers: "$54.6bn" makes the search return 0.
- SSRN-only working papers are missing from the catalog. After one or two empty searches for one, tell the user to check SSRN.

## Rules

- Keep searches to what the user needs. The library forbids large-volume, continuous or systematic fetching. Don't loop over long reference lists without asking the user first.
- Give the user `fulldisplay_url`. Full text needs their own NCCU login, never ask for their password.
