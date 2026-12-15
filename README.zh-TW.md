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

