# 查詢指南 Query Guide

給 AI Agent 與使用者的查法手冊。

## 下關鍵詞

1. **一次放 3 到 5 個英文詞。** 每個詞都要出現才算命中，詞太多會變 0 筆。
   0 筆時先刪詞，再換一組詞。報紙標題例外，用 6 到 8 個字。
2. **標題裡的 `$` 和數字拿掉。**
   `Comcast launches $54.6bn hostile bid for Disney` 改查 `Comcast launches hostile bid Disney`。自己補的年份可以留，例如 `2004`。

## 依用途

| 想做什麼 | 怎麼下 | 例子 |
|---|---|---|
| 查某篇論文有沒有 | 標題裡 4 到 6 個有辨識度的字 | `exemption effects auditor changes` 找到 Hoffman 與 Nagy 2016 |
| 看題目有沒有人做過 | 3 到 4 個主題詞，加 `--sort date` 看最新 | `audit quality spillover --sort date` |
| 找報紙原文 | 標題前 6 到 8 個英文字，去掉 `$` 和數字 | `Disney lines up defence against Comcast`，Financial Times 2004-02-13 |
| 查館藏書 | 中文書名或作者 | `台灣公司治理雙年報` |
| 翻頁 | 同一組詞加 `--offset 10`、`--offset 20` | 每頁不重複 |

## 讀結果

- `ispartof` 常把刊名、卷期、頁碼寫在一起，例如 `Managerial auditing journal, 2016-01, Vol.31 (4/5), p.387-402`。
- 同一篇報導常有好幾個版次，例如 London、Europe、USA edition，措辭略有不同。
- `type` 看資料類型：`book`、`article`、`newspaper_article`、`dissertation`。
- `fulldisplay_url` 開圖書館書目頁，登入後按「線上可獲得」讀全文。館藏書的 recordid 以 `alma` 開頭，書目頁會顯示索書號與館藏位置。

## 查不到時

- 只在 SSRN 上、還沒刊出的工作論文不在館藏裡，改去 SSRN 找。
- 換同義詞，例如 `spillover` 改 `contagion`，`earnings management` 改 `accruals`。
- 不要連續狂查。圖書館規範禁止大量、連續或有系統的擷取，工具已限每秒一次。
