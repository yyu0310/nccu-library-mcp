# Architecture

## Data flow

1. The user or an agent runs `nccu-library search` on the command line or calls `search_library` over MCP.
2. Both call `library.search(q, limit, offset, sort)`.
3. `search()` validates the parameters, replaces commas in `q`, waits for the rate limit, and sends one GET to `https://nccu.primo.exlibrisgroup.com/primaws/rest/pub/pnxs`.
4. The response is a list of pnx records. `_doc()` maps each to a flat record.
5. The CLI prints text or JSON. The MCP server returns the dict.

## Request parameters

| Parameter | Value | Note |
|---|---|---|
| `inst` | `886NCCU_INST` | NCCU's institution code |
| `vid` | `886NCCU_INST:886NCCU_INST` | Discovery view |
| `scope` | `MyInst_and_CI` | Local holdings plus Primo Central |
| `tab` | `Everything` | |
| `q` | `any,contains,<words>` | Comma is the separator |
| `sort` | `rank` or `date_d` | CLI `date` maps to `date_d` |
| `limit`, `offset` | 1 to 50, 0 and up | |

## Field mapping

| Record field | pnx source, first that exists |
|---|---|
| `title` | `display.title`, `addata.atitle`, `addata.btitle` |
| `creator` | `display.creator`, `addata.au`, all values joined with `; ` |
| `ispartof` | `display.ispartof`, `addata.jtitle` |
| `date` | `addata.date`, `search.creationdate`, `display.creationdate` |
| `type` | `display.type` |
| `source` | `display.source` |
| `recordid` | `control.recordid` |
| `fulldisplay_url` | built from `recordid` and the record's `context`, `L` or `PC` |
| `abstract` | `addata.abstract`, `display.description`, HTML tags removed |

## Design choices

- Standard library only for the HTTP call. The only dependency is `mcp`, for the server.
- One process-wide rate limit of one request per second. Two processes each keep their own.
- There is no cache, and a failed request is not retried. An HTTP error status raises `RuntimeError`. A timeout or a network failure raises `URLError` or `TimeoutError`.
