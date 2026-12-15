# NCCU Library MCP

Search the library catalog of NCCU, National Chengchi University, from your AI
agent or your terminal: books on the shelf, journal articles, theses and
newspaper archives such as the Financial Times. You get titles, authors,
journals, dates and a link to each record page. Abstracts come with `--json`
and with the MCP tool.

## Usage rules

- This tool only reads bibliographic records from the library's public Primo
  search. It does not download full text and does not get around any login.
- To download the full text of a paper, journal or newspaper article you still
  need to be NCCU faculty, staff or a student, and sign in to the library with
  your own personal account.
- You must follow the library's rules for electronic resources:
  [國立政治大學圖書館電子資源使用要點](https://www.lib.nccu.edu.tw/p/404-1000-918.php?Lang=zh-tw).
  Article 4 forbids fetching or downloading in a "large-volume, continuous or
  systematic" way, and the library explains what counts as heavy use in
  [this FAQ](https://www.lib.nccu.edu.tw/p/404-1000-4429.php?Lang=zh-tw).
- Keep the built-in rate limit of one request per second. Don't use this for
  bulk or automated batch searching.

This is a personal project with no affiliation to NCCU.

![nccu-library search in a terminal](docs/demo.png)

The same search on the NCCU library website returns the same 236 hits, with
the same first three records:

![The same search on the NCCU library website](docs/web-search.png)

## Two ways to use it

| You use | You install | |
|---|---|---|
| **Claude Code** | the `nccu-library` CLI and a skill | Recommended, three commands to install |
| Claude Desktop or another MCP client | the MCP server | Works with any app that supports local MCP servers |

In Claude Code the agent runs the CLI and reads the records it prints. The
skill gives Claude the command and the search wording rules, so Claude calls
`nccu-library` when you ask about the NCCU library. Steps for both are under [Install](#install).

## What it's for

| You want to | Ask your agent, or run |
|---|---|
| Check whether the library has a book | `nccu-library search "台灣公司治理雙年報"` |
| See what's already published on your thesis topic | `nccu-library search "audit quality spillover" --sort date` |
| Find a newspaper article from a clipping or a citation | `nccu-library search "Disney lines up defence against Comcast"` |
| Confirm a reference's journal, volume and date | search its title, read `ispartof` and `date` |

Open `fulldisplay_url` in your browser, sign in, and use the library's own
"available online" link to read the full text.

## Search tips

- **Use 3 to 5 English words at a time.** Every word has to match, so a long
  query drops to 0 hits. When that happens, drop words or try another set.
  Newspaper headlines are the exception, use 6 to 8 of their words.
- **Drop `$` signs and numbers from titles.** For "Comcast launches $54.6bn
  hostile bid for Disney", search "Comcast launches hostile bid Disney". A year
  you add yourself, like 2004, is fine.

More recipes in [QUERY_GUIDE.md](QUERY_GUIDE.md).

## Install

**Quick start:** paste this to your AI coding agent.

> Set up this tool for me https://github.com/yyu0310/nccu-library-mcp and read its README first

Setup needs no password, and the agent can run every step below. Install it on
the computer where you run Claude Code or Claude Desktop. The claude.ai website
and the mobile app have no local program to run.

**Step 0: make sure [uv](https://docs.astral.sh/uv/) exists.** Run `uv --version`.
If it's missing:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source "$HOME/.local/bin/env"
```

On Windows PowerShell: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`,
then open a new window.

### Claude Code: CLI and skill

```bash
uv tool install git+https://github.com/yyu0310/nccu-library-mcp
mkdir -p ~/.claude/skills/nccu-library
curl -fsSL https://raw.githubusercontent.com/yyu0310/nccu-library-mcp/main/skills/nccu-library/SKILL.md -o ~/.claude/skills/nccu-library/SKILL.md
```

Restart Claude Code and ask something like "政大圖書館有沒有收 Duguay 2020 那篇審計外溢的論文".
The skill gives Claude the `nccu-library` command and the search wording rules.

Run it yourself:

```bash
nccu-library search "Comcast Disney hostile bid" --limit 3
nccu-library search "audit quality spillover" --sort date --offset 10
nccu-library search "corporate governance" --json
```

`--limit` takes 1 to 50, `--offset` pages through results, `--sort` is `rank` or
`date`, `--json` prints the full records, `-v` prints request logs to stderr.
Update with `uv tool upgrade nccu-library-mcp`.

### Claude Desktop and other MCP clients

Add this to the client's MCP config. For Claude Desktop that's `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "nccu-library": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/yyu0310/nccu-library-mcp", "nccu-library-mcp"]
    }
  }
}
```

It adds one tool, `search_library`, with the same parameters as the CLI:
`q`, `limit`, `offset`, `sort`. Tested with the MCP Python SDK client over
stdio. Claude Desktop should work the same way but hasn't been tested.

### From source

```bash
git clone https://github.com/yyu0310/nccu-library-mcp && cd nccu-library-mcp
uv venv && uv pip install -e ".[test]"
.venv/bin/pytest tests    # live tests, needs network
```

## What each record contains

| Field | Meaning |
|---|---|
| `title` | Title |
| `creator` | Authors, `;` separated |
| `ispartof` | Journal or newspaper, often with volume, issue and pages |
| `date` | Publication date |
| `type` | `book`, `article`, `newspaper_article`, `dissertation`, ... |
| `source` | Database the record comes from, e.g. Global Newsstream |
| `recordid` | Primo record id |
| `fulldisplay_url` | Record page on the NCCU library site |
| `abstract` | Abstract, when the database provides one |

Any field can be empty.

## Limitations

- Working papers that only exist on SSRN are not in the catalog.
- Records come from what NCCU subscribes to. A hit means the library has a
  record for the item. Some editions or years may still be missing online.
- The cap is one request per second for each running process. Two processes at the same time each keep that cap.

## Related

- [nccu-course-mcp](https://github.com/yyu0310/nccu-course-mcp): search NCCU course listings, check timetable conflicts, read syllabi.

## License

[PolyForm Noncommercial 1.0.0](LICENSE). Free for personal study, academic
research and other noncommercial use. Commercial use is not allowed.
