# NCCU Library MCP

讓 AI Agent 或終端機直接查政大圖書館的館藏與電子資源：架上的書、期刊論文、學位論文，以及 Financial Times 這類報紙資料庫。
一次拿到標題、作者、刊名、日期和每筆書目頁的連結。
摘要在 `--json` 與 MCP 工具的回傳裡。

## 使用規範

- 本工具只查書目資料，來源是圖書館的 Primo 公開搜尋。不下載全文，也不繞過任何登入。
- 下載論文、期刊、報紙全文，仍須具政大教職員生身份，用個人專屬帳號登入圖書館。
- 使用者須遵守政大圖書館電子資源使用規範：[國立政治大學圖書館電子資源使用要點](https://www.lib.nccu.edu.tw/p/404-1000-918.php?Lang=zh-tw)。
  第四條禁止以「大量、連續或有系統的方式擷取、下載」，怎樣算大量見圖書館的 [這則 FAQ](https://www.lib.nccu.edu.tw/p/404-1000-4429.php?Lang=zh-tw)。
- 限流照預設，每秒最多一次請求。勿大量或自動化批次查詢。

本工具是個人專案，與政大無隸屬關係。

![在終端機跑 nccu-library search](docs/demo.png)

同一組關鍵詞在政大圖書館網站查，一樣是 236 筆，前三筆也相同：

![同一組關鍵詞在政大圖書館網站的查詢結果](docs/web-search.png)

## 兩種用法

| 你用的工具 | 要裝什麼 | |
|---|---|---|
| **Claude Code** | `nccu-library` CLI 加一個 skill | 推薦，不用設定 MCP |
| Claude Desktop 或其他 MCP 客戶端 | MCP server | 支援本機 MCP 的 AI 都能接 |

Claude Code 會自己跑 CLI，只讀需要的那幾筆。
skill 讓 Claude 知道有這個指令，問到政大圖書館就會用它。
兩種用法的步驟都在[安裝](#安裝)。

## 用途

| 你想 | 跟 Agent 說，或自己跑 |
|---|---|
| 查圖書館有沒有某本書 | `nccu-library search "台灣公司治理雙年報"` |
| 看論文題目有沒有人做過 | `nccu-library search "audit quality spillover" --sort date` |
| 從剪報或引用找報紙原文 | `nccu-library search "Disney lines up defence against Comcast"` |
| 核對參考文獻的刊名、卷期、日期 | 搜標題，看 `ispartof` 和 `date` |

用瀏覽器開 `fulldisplay_url`，登入後按圖書館頁面上的「線上可獲得」讀全文。

## 搜尋提醒

- **一次放 3 到 5 個英文詞。** 每個詞都要出現才算命中，詞太多會變 0 筆。0 筆時先刪詞，或換一組詞再查。報紙標題例外，用標題裡的 6 到 8 個字。
- **標題裡的 `$` 和數字拿掉。** 「Comcast launches $54.6bn hostile bid for Disney」改查「Comcast launches hostile bid Disney」。自己補的年份，例如 2004，可以留著。

更多查法見 [QUERY_GUIDE.md](QUERY_GUIDE.md)。

## 安裝

**快速開始：** 把這段貼給你的 AI Coding Agent。

> 幫我裝這個工具 https://github.com/yyu0310/nccu-library-mcp ，先讀 README.zh-TW.md

安裝不需要密碼，每一步都可以交給 Agent 做。
工具跑在你自己的電腦上，claude.ai 網頁版和手機 App 用不了。

**第 0 步：確認有 [uv](https://docs.astral.sh/uv/)。** 跑 `uv --version`，沒有的話：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source "$HOME/.local/bin/env"
```

Windows PowerShell 跑 `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`，再開一個新視窗。

### Claude Code：CLI＋skill

```bash
uv tool install git+https://github.com/yyu0310/nccu-library-mcp
mkdir -p ~/.claude/skills/nccu-library
curl -fsSL https://raw.githubusercontent.com/yyu0310/nccu-library-mcp/main/skills/nccu-library/SKILL.md -o ~/.claude/skills/nccu-library/SKILL.md
```

重開 Claude Code，問「政大圖書館有沒有收 Duguay 2020 那篇審計外溢的論文」。
skill 會告訴 Claude 有 `nccu-library` 這個指令、關鍵詞怎麼下。

自己跑：

```bash
nccu-library search "Comcast Disney hostile bid" --limit 3
nccu-library search "audit quality spillover" --sort date --offset 10
nccu-library search "corporate governance" --json
```

- `--limit` 一次幾筆，1 到 50
- `--offset` 翻頁
- `--sort rank` 依相關度排，`--sort date` 由新到舊
- `--json` 印完整資料
- `-v` 把請求紀錄印到 stderr

更新用 `uv tool upgrade nccu-library-mcp`。

### Claude Desktop 與其他 MCP 客戶端

加進客戶端的 MCP 設定，Claude Desktop 是 `claude_desktop_config.json`：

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

會多一個工具 `search_library`，參數跟 CLI 一樣：`q`、`limit`、`offset`、`sort`。

- 已用 MCP Python SDK 的 stdio 客戶端實測。
- Claude Desktop 理論上相同，未實測。

### 從原始碼

```bash
git clone https://github.com/yyu0310/nccu-library-mcp && cd nccu-library-mcp
uv venv && uv pip install -e ".[test]"
.venv/bin/pytest tests    # 實打圖書館，需要網路
```

## 每筆資料有什麼

| 欄位 | 意思 |
|---|---|
| `title` | 標題 |
| `creator` | 作者，用 `;` 分隔 |
| `ispartof` | 刊名或報名，常附卷期與頁碼 |
| `date` | 出版日期 |
| `type` | `book`、`article`、`newspaper_article`、`dissertation` 等 |
| `source` | 來源資料庫，例如 Global Newsstream |
| `recordid` | Primo 書目編號 |
| `fulldisplay_url` | 政大圖書館的書目頁 |
| `abstract` | 摘要，資料庫有提供才有 |

任何欄位都可能是空的。

## 限制

- 只在 SSRN 上的工作論文，館藏查不到。
- 收錄範圍取決於政大訂了什麼。查得到表示圖書館有這筆書目。有些版次或年份線上讀不到。
- 限流只管同一個程式。同時開兩個，各自算各自的。

## 相關專案

- [nccu-course-mcp](https://github.com/yyu0310/nccu-course-mcp)：查政大課程、檢查衝堂、讀教學大綱。

## 授權

[PolyForm Noncommercial 1.0.0](LICENSE)。個人學習、學術研究等非商業用途可自由使用，不可商用。
