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

