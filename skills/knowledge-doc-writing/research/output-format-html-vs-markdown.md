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

## 對 skill 規則的影響

- 有來源支持的場景已納入 S5 的三類 Markdown 條件。
- 「一份內容輸出多種格式」只納入一部分：使用者同時要兩種格式時，Markdown 是正本。
- 草稿與短文件未納入，因為多半不是本 skill 的產出。

## 限制

- Cloudflare 的數字來自含導覽與 script 的一般網頁，不能套用到本 skill 的固定模板；模板本身的 token 差距尚未量測。
- 格式對 LLM 理解準確度的影響尚未調查。
- 倡議文章反映作者的工作方式，不是對照實驗。

[wtd]: https://www.writethedocs.org/guide/docs-as-code/
[google]: https://google.github.io/styleguide/docguide/philosophy.html
[thariq]: https://claude.dev/blog/using-claude-code-the-unreasonable-effectiveness-of-html/
[cf]: https://blog.cloudflare.com/markdown-for-agents/
[gh-diagrams]: https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams
[gh-html]: https://github.com/orgs/community/discussions/29863
[obsidian]: https://raw.githubusercontent.com/obsidianmd/obsidian-help/master/en/Files%20and%20folders/Accepted%20file%20formats.md
[docusaurus]: https://docusaurus.io/docs/markdown-features
[confluence]: https://community.atlassian.com/forums/discussion/2476810/is-it-possible-to-create-a-confluence-page-by-uploading-a-markdown-file
