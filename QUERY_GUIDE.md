# 查詢指南

本頁說明關鍵詞寫法、結果欄位，以及查無資料時的處理。

## 關鍵詞寫法

1. **一次輸入 3 到 5 個英文詞。** 每個詞都要出現才算命中，詞數過多會查無結果。
   查無結果時，先減少詞數，再改用另一組詞。報紙標題例外，取 6 到 8 個英文詞。
2. **移除標題中的 `$` 與數字。**
   `Comcast launches $54.6bn hostile bid for Disney` 改查 `Comcast launches hostile bid Disney`。自行補上的年份可以保留，例如 `2004`。

## 依用途

| 需求 | 關鍵詞寫法 | 範例 |
|---|---|---|
| 確認館藏是否收錄某篇論文 | 標題中 4 到 6 個有辨識度的英文詞 | `exemption effects auditor changes` 找到 Hoffman 與 Nagy 2016 |
| 確認題目是否已有人研究 | 3 到 4 個主題詞，加 `--sort date` 檢視最新文獻 | `audit quality spillover --sort date` |
| 找報紙原文 | 標題前 6 到 8 個英文詞，移除 `$` 與數字 | `Disney lines up defence against Comcast`，Financial Times 2004-02-13 |
| 查館藏書 | 中文書名或作者 | `台灣公司治理雙年報` |
| 翻頁 | 同一組詞加 `--offset 10`、`--offset 20` | 每頁不重複 |

## 讀結果

- `ispartof` 常把刊名、卷期、頁碼寫在一起，例如 `Managerial auditing journal, 2016-01, Vol.31 (4/5), p.387-402`。
- 同一篇報導常有數個版次，例如 London、Europe、USA edition，措辭略有不同。
- `type` 為資料類型：`book`、`article`、`newspaper_article`、`dissertation`。
- `fulldisplay_url` 為圖書館書目頁，登入後點選「線上可獲得」閱讀全文。館藏書的 recordid 以 `alma` 開頭，書目頁會顯示索書號與館藏位置。

## 查不到時

- 僅刊登於 SSRN、尚未刊出的工作論文不在館藏目錄中，請改至 SSRN 查詢。
- 改用同義詞，例如 `spillover` 改 `contagion`，`earnings management` 改 `accruals`。
- 避免短時間內密集查詢。圖書館規範禁止大量、連續或有系統的擷取，本工具已限制每秒一次。
