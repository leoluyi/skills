# HTML 轉 Markdown

保留核心知識文字與靜態圖表，放棄互動；章節順序與信任欄位的值不變。
只對操作有意義的句子（例如「拖曳滑桿」）刪掉，它所說明的結論留下。
發現過期或寫錯的內容，另外告訴使用者，不在轉檔時順手改。

流程與架構圖轉檔後只留 Mermaid，所以先補齊它。
其他圖的 SVG 會存到 `<doc>.assets/`，要跟 Markdown 一起交付。
有 Python 時執行 `python3 scripts/check_html.py <doc>.html`，把「SVG 有、Mermaid 沒有」的節點與連線補進 Mermaid；沒有就逐張圖目視比對。

有 pandoc 時，在本 skill 目錄執行：

```bash
pandoc <doc>.html -f html -t gfm-raw_html --wrap=none \
  --lua-filter=scripts/html2md.lua -o <doc>.md
```

stderr 每一行都是一處沒能轉換的內容，逐項手動補上。
不是用 `assets/shell.html` 產出的 HTML 也能轉，但通常會有較多項目要補。

沒有 pandoc 時，照下表手動轉：

| HTML | Markdown |
|---|---|
| `#trust` 的 `<dl>` | 檔首 YAML frontmatter，格式見 [blocks.md](blocks.md) 的組裝順序模板 |
| `.thesis` | blockquote |
| 記憶點清單 | 清單，關鍵字維持粗體 |
| 附 Mermaid 的 `<figure>` | 留 Mermaid，移除 SVG，圖說接在後面用斜體 |
| 其他 `<figure>` | SVG 存成 `<doc>.assets/figure-<n>.svg` 並引用，`var(--…)` 換成實際色碼，補上 `xmlns` |
| `.walkthrough` 的 `ol.steps` | 有序清單 |
| `.explorer` | 留預設參數、預設結果與靜態圖，移除滑桿與 model；過程播放留轉折那一刻的靜態圖、圖說與關鍵時刻表 |
| `.tabs` 的每個 `<section>` | 依序展開，保留各自的標題 |
| `<details>` | 展開，`<summary>` 成為一行引言；自測題的答案移到附錄末尾 |
| 表格 cell 內的清單 | 攤平成一行，用「；」分隔 |
| 合併儲存格 | 拆開，把值填進每一格 |
| `.adr` 的 `<dl>` | 粗體詞條，下接說明段落 |
| `href="#id"` | 指向該段落所屬標題的 GitHub slug；`#src-<id>` 改指來源 URL |
| `<style>`、`<script>` | 移除 |

**完成條件**：核心文字、表格、程式碼區塊與每個分頁的內容都在 Markdown 裡；每張圖都以 Mermaid 或 `.svg` 檔呈現；頁內連結都指得到標題；stderr 的項目都已補上或回報給使用者。
