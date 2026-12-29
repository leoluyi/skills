# 輸出格式調查：HTML 為預設時，哪些場景仍適合 Markdown

調查日期：2026-12-29。
用途：支撐 `SKILL.md` S5 的輸出格式規則，屬研發參考，不是 runtime 指令。

## 結論

給人閱讀、少有人手改的成品用 HTML。
會被手改、被 diff 或主要由機器讀取的文件用 Markdown。

## 有來源支持的場景

| 場景 | 理由 | 來源 | 查證程度 |
|---|---|---|---|
| Git 與 PR review | 文件沿用程式碼的工具鏈，包含版本控制、純文字標記與 code review | [Write the Docs][wtd]、[Google docguide][google] | 已核對原文 |
| 持續由人手改 | HTML 倡議者 Thariq Shihipar 改用 HTML 的前提，是他多半請 Claude 修改，不再親手編輯 | [Claude blog, 2026-05-20][thariq] | 已核對原文 |
| 主要給 agent 讀 | 同一篇文章 HTML 為 16,180 tokens，Markdown 為 3,150 tokens，約少 80% | [Cloudflare, 2026-02-12][cf] | 已核對原文 |
| GitHub 原生渲染 | Markdown 檔、PR、issue 與 wiki 直接渲染 Mermaid | [GitHub Docs][gh-diagrams] | 已核對原文 |
| GitHub 不渲染 `.html` | 開啟 repo 內的 HTML 檔看到的是原始碼，要另用 GitHub Pages 發布 | [GitHub Community][gh-html] | 僅看搜尋摘錄，未找到官方文件明文 |
| Obsidian | 支援的檔案格式列有 `.md`，未列 `.html` | [obsidian-help][obsidian] | 由 `agy` 開頁回報，未另行核對 |
| 靜態網站產生器 | Docusaurus 以 Markdown 為主要撰寫格式 | [Docusaurus][docusaurus] | 由 `agy` 開頁回報，未另行核對 |

關鍵原文：

- Thariq Shihipar："When I do make edits, I’m usually prompting Claude to edit them, which removes one of Markdown’s largest benefits."
- Google docguide："HTML is generally not encouraged."
- Write the Docs："you should be writing documentation with the same tools as code"

## 推論，尚無專門查證

- **修改中的草稿、spec、plan**：Markdown 標記較少，適合來回修改，定稿後再轉 HTML。
- **短文件**：README、ADR、changelog、runbook 少有圖或互動，HTML 外殼的效益低。
- **一份內容輸出多種格式**：以 Markdown 為 source，再轉成 HTML、PDF 或 docx。

## 反例：Confluence

Wiki 不等於適合 Markdown。
[Atlassian 社群討論][confluence]指出 Confluence 內建 importer 支援 HTML，不支援上傳 `.md`。
此項僅看搜尋摘錄，未實測。
因此 S5 的條件寫成「a wiki that takes Markdown」，不是所有 wiki。

## 較新的方向：知識本體與呈現分離

2026 年的討論重點，從「輸出 HTML 還是 Markdown」移向把兩者分工。
Markdown 保存知識並由 agent 持續維護，HTML 是從它產生的 view。

| 方向 | 內容 | 來源 | 查證程度 | 採用決定 |
|---|---|---|---|---|
| LLM Wiki | LLM 維護一組互相連結的 Markdown 頁面，新素材進來時更新相關頁面，並定期檢查矛盾、過期內容與孤兒頁 | [Karpathy, 2026-04-04][llm-wiki] | 已核對原文 | 採用「持續更新的文件以 Markdown 為正本」；wiki 維護流程不屬於本 skill |
| Open Knowledge Format | 把 LLM Wiki 模式整理成 Markdown 加 YAML frontmatter 的開放規格 | [Google Cloud, 2026-06][okf-blog] | 已核對原文 | 不採用整套規格 |
| OKF v0.2 信任欄位 | `sources`、`generated`、`verified`、`status`、`stale_after`，產生者與查證者分開記錄 | [okf.md 註解版規格][okf-spec] | 已核對註解版，未核對正式 SPEC.md | 採用 `sources`、`verified`、`stale_after` |
| Self-updating docs | agent 監看 merge，比對程式碼與文件後開 docs PR | [Augment Code][self-updating] | 僅看搜尋摘錄，來源為廠商 | 不採用，適用於跟程式碼綁定的文件 |
| Generative UI | A2UI 1.0 讓 agent 以互動畫面回應 | [Google Developers Blog][a2ui] | 已核對原文摘錄 | 不採用，處理的是 app 回應，不是長期文件 |

不採用整套 OKF，是因為規格仍新：調查時為 v0.3（2026-11-18），從 v0.1 到 v0.3 約五個月。
本 skill 也不產出 OKF 必填的 `type`，因此輸出不宣稱符合 OKF。

`stale_after` 在沒有已知事件時採六個月或十二個月，這是本 skill 自訂的預設值，沒有外部依據。

## 對 skill 規則的影響

- 有來源支持的場景已納入 S5 的 Markdown 條件。
- 會持續更新或屬於一組知識頁面的文件，以 Markdown 為正本，HTML 由它產生。
- S6 要求新文件與整份重構的文件記錄三個信任欄位。
- 「一份內容輸出多種格式」只納入一部分：使用者同時要兩種格式時，Markdown 是正本。
- 草稿與短文件未納入，因為多半不是本 skill 的產出。

## 限制

- Cloudflare 的數字來自含導覽與 script 的一般網頁，不能套用到本 skill 的固定模板；模板本身的 token 差距尚未量測。
- 格式對 LLM 理解準確度的影響尚未調查。
- 倡議文章反映作者的工作方式，不是對照實驗。

[llm-wiki]: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
[okf-blog]: https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing
[okf-spec]: https://okf.md/spec/
[self-updating]: https://www.augmentcode.com/guides/self-updating-documentation-docs-agents-sync
[a2ui]: https://developers.googleblog.com/a2ui-10-build-delightful-fast-reliable-agentic-experiences/
[wtd]: https://www.writethedocs.org/guide/docs-as-code/
[google]: https://google.github.io/styleguide/docguide/philosophy.html
[thariq]: https://claude.dev/blog/using-claude-code-the-unreasonable-effectiveness-of-html/
[cf]: https://blog.cloudflare.com/markdown-for-agents/
[gh-diagrams]: https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams
[gh-html]: https://github.com/orgs/community/discussions/29863
[obsidian]: https://raw.githubusercontent.com/obsidianmd/obsidian-help/master/en/Files%20and%20folders/Accepted%20file%20formats.md
[docusaurus]: https://docusaurus.io/docs/markdown-features
[confluence]: https://community.atlassian.com/forums/discussion/2476810/is-it-possible-to-create-a-confluence-page-by-uploading-a-markdown-file
