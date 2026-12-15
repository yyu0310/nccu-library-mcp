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

