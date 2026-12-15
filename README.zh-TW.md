# NCCU Library MCP

讓 AI Agent 或終端機直接查政大圖書館的館藏與電子資源：架上的書、期刊論文、學位論文，以及 Financial Times 這類報紙資料庫。
一次取得標題、作者、刊名、日期與每筆書目頁的連結。
摘要在 `--json` 與 MCP 工具的回傳裡。

## 使用規範

- 本工具只查書目資料，來源是圖書館的 Primo 公開搜尋。不下載全文，也不繞過任何登入。
- 下載論文、期刊或報紙全文，須具政大教職員生身份，並以個人專屬帳號登入圖書館。
- 使用者須遵守政大圖書館電子資源使用規範：[國立政治大學圖書館電子資源使用要點](https://www.lib.nccu.edu.tw/p/404-1000-918.php?Lang=zh-tw)。
  第四條禁止以「大量、連續或有系統的方式擷取、下載」，何種情況算大量，見圖書館的 [這則 FAQ](https://www.lib.nccu.edu.tw/p/404-1000-4429.php?Lang=zh-tw)。
- 請維持內建限流，每秒最多一次請求。勿大量或自動化批次查詢。

本工具是個人專案，與政大無隸屬關係。

![在終端機執行 nccu-library search](docs/demo.png)

同一組關鍵詞在政大圖書館網站查詢，同樣得到 236 筆，前三筆亦相同：

![同一組關鍵詞在政大圖書館網站的查詢結果](docs/web-search.png)

## 兩種用法

| 使用的工具 | 安裝項目 | |
|---|---|---|
| **Claude Code** | `nccu-library` CLI 與 skill | 建議採用，三行指令即可安裝 |
| Claude Desktop 或其他 MCP 客戶端 | MCP server | 支援本機 MCP 的 AI 工具皆可使用 |

Claude Code 會執行 CLI，並讀取該次指令輸出的書目。
skill 寫明 `nccu-library` 的指令與關鍵詞寫法，詢問政大圖書館時，Claude 會呼叫這個指令。
兩種用法的步驟都在[安裝](#安裝)。

## 用途

| 需求 | 交給 Agent，或自行執行 |
|---|---|
| 確認圖書館是否收錄某本書 | `nccu-library search "台灣公司治理雙年報"` |
| 確認論文題目是否已有人研究 | `nccu-library search "audit quality spillover" --sort date` |
| 從剪報或引用找報紙原文 | `nccu-library search "Disney lines up defence against Comcast"` |
| 核對參考文獻的刊名、卷期、日期 | 搜尋標題，核對 `ispartof` 與 `date` |

以瀏覽器開啟 `fulldisplay_url`，登入後點選圖書館頁面上的「線上可獲得」，閱讀全文。

## 搜尋提醒

- **一次輸入 3 到 5 個英文詞。** 每個詞都要出現才算命中，詞數過多會查無結果。查無結果時，先減少詞數或改用另一組詞。報紙標題例外，取標題中 6 到 8 個英文詞。
- **移除標題中的 `$` 與數字。** 「Comcast launches $54.6bn hostile bid for Disney」改查「Comcast launches hostile bid Disney」。自行補上的年份，例如 2004，可以保留。

更多查詢方式見 [QUERY_GUIDE.md](QUERY_GUIDE.md)。

## 安裝

**快速開始：** 將以下文字貼給你的 AI coding agent。

> 幫我裝這個工具 https://github.com/yyu0310/nccu-library-mcp ，先讀 README.zh-TW.md

安裝過程不需要密碼，Agent 可以逐步執行下列指令。
請安裝在執行 Claude Code 或 Claude Desktop 的電腦上。claude.ai 網頁版與手機 App 沒有可執行的本機程式。

**第 0 步：確認有 [uv](https://docs.astral.sh/uv/)。** 執行 `uv --version`，若尚未安裝：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source "$HOME/.local/bin/env"
```

Windows PowerShell 執行 `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`，再開啟新視窗。

### Claude Code：CLI＋skill

```bash
uv tool install git+https://github.com/yyu0310/nccu-library-mcp
mkdir -p ~/.claude/skills/nccu-library
curl -fsSL https://raw.githubusercontent.com/yyu0310/nccu-library-mcp/main/skills/nccu-library/SKILL.md -o ~/.claude/skills/nccu-library/SKILL.md
```

重新啟動 Claude Code，詢問「政大圖書館有沒有收 Duguay 2020 那篇審計外溢的論文」。
skill 會告訴 Claude 有 `nccu-library` 這個指令，以及關鍵詞寫法。

自行執行：

```bash
nccu-library search "Comcast Disney hostile bid" --limit 3
nccu-library search "audit quality spillover" --sort date --offset 10
nccu-library search "corporate governance" --json
```

- `--limit` 每次回傳筆數，1 到 50
- `--offset` 翻頁
- `--sort rank` 依相關度排序，`--sort date` 由新到舊
- `--json` 輸出完整資料
- `-v` 將請求紀錄輸出到 stderr

更新指令：`uv tool upgrade nccu-library-mcp`。

### Claude Desktop 與其他 MCP 客戶端

寫入客戶端的 MCP 設定，Claude Desktop 是 `claude_desktop_config.json`：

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

設定後會新增工具 `search_library`，參數與 CLI 相同：`q`、`limit`、`offset`、`sort`。

- 已用 MCP Python SDK 的 stdio 客戶端實測。
- Claude Desktop 理論上相同，未實測。

### 從原始碼

```bash
git clone https://github.com/yyu0310/nccu-library-mcp && cd nccu-library-mcp
uv venv && uv pip install -e ".[test]"
.venv/bin/pytest tests    # 連線圖書館實測，需要網路
```

## 書目欄位

| 欄位 | 說明 |
|---|---|
| `title` | 標題 |
| `creator` | 作者，用 `;` 分隔 |
| `ispartof` | 刊名或報名，常附卷期與頁碼 |
| `date` | 出版日期 |
| `type` | `book`、`article`、`newspaper_article`、`dissertation` 等 |
| `source` | 來源資料庫，例如 Global Newsstream |
| `recordid` | Primo 書目編號 |
| `fulldisplay_url` | 政大圖書館的書目頁 |
| `abstract` | 摘要，資料庫有提供時才有 |

任何欄位都可能為空值。

## 限制

- 僅刊登於 SSRN 的工作論文，不在館藏目錄中。
- 收錄範圍取決於政大訂閱的資源。有命中代表圖書館有這筆書目。部分版次或年份沒有線上全文。
- 限流僅作用於單一程式。同時執行兩個程式時，各自獨立計算。

## 相關專案

- [nccu-course-mcp](https://github.com/yyu0310/nccu-course-mcp)：查政大課程、檢查衝堂、讀教學大綱。

## 授權

[PolyForm Noncommercial 1.0.0](LICENSE)。個人學習、學術研究等非商業用途可自由使用，不可商用。
