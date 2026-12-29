<div align="center">

# My Skills

**寫出像真人正體中文的 agent 技能，直接來自我的 `~/.skills`。**

[![Skills](https://img.shields.io/badge/skills-28-6d4aff?style=flat-square)](#技能目錄)
[![License: MIT](https://img.shields.io/badge/license-MIT-3ba55d?style=flat-square)](LICENSE)
[![Runs on](https://img.shields.io/badge/runs%20on-Claude%20Code%20·%20Cursor%20·%20Codex-0ea5a3?style=flat-square)](#30-秒安裝)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-6d4aff?style=flat-square)](CONTRIBUTING.md)
[![Live catalog](https://img.shields.io/badge/live-catalog-000?style=flat-square&logo=github)](https://leoluyi.tw/skills/)

[English](README.md) · **繁體中文** · [互動式目錄 ↗](https://leoluyi.tw/skills/)

</div>

我個人的 `~/.skills` repo，是我日常在 **Claude Code、Cursor、Codex** 上用的 [`SKILL.md`](https://agentskills.io) 技能、腳本與工具。這是個人工具箱，不是單一用途的產品：它跟著我的工作需要往任何方向長，放在這裡都是公開的，因為對別人可能也有用。

目前技能偏向**繁體中文寫作**（去 AI 味、台灣在地化、商務公文），因為這正是 GitHub 上少有人做的一塊：讓文字讀起來對**台灣**讀者自然，去掉 AI 味、去掉陸用語、去掉職場黑話。其他技能與工具跟它們並存，之後也會陸續加進來。

---

## 為什麼有這些

市面上的 AI 寫作工具幾乎都預設英文。對**台灣**讀者來說，它們留下的缺口正是這些技能要補的：

- **只顧英文**：去 AI 味、語氣檢查、風格工具都對著英文調校，完全抓不到中文裡的破綻。
- **通用中文，不是台灣中文**：所謂的「中文」支援通常是大陸用法。這些技能是照著台灣人實際的書寫習慣寫成的。
- **混進來的陸用語與簡體**：陸用語、互聯網黑話、殘留簡體字會滲進正體中文；在地化技能抓得出來，又不誤傷真正的術語。
- **AI 味與職場黑話**：那種一致的節奏、模稜兩可和填充語，中英文都一起清掉。

## 這裡有什麼

- **天生可攜**：每個技能都能在 Claude Code 和 Codex（以及任何相容 [agentskills.io](https://agentskills.io) 的 agent）上跑。不需外部工具或 API，工具專屬功能不會是必要條件。
- **自足**：每個技能都能獨立完成自己的工作，提到其他相關技能只是額外參考，不是前置條件。
- **要贏過 baseline**：技能要在真實 eval 上贏過「不用技能」才會上架。
- **目前以寫作為主**：下面的目錄是台灣優先的中文寫作，涵蓋去 AI 味、陸用語轉台灣用語、白話翻譯、部落格、簽呈／RFP／評估報告。範圍是開放的，不是固定的。
- **兩個走得更遠的**：[`infographic-design`](skills/infographic-design/SKILL.md)（設計系統級的說明圖表）與 [`knowledge-doc-writing`](skills/knowledge-doc-writing/SKILL.md)（Diátaxis 文件紀律）是專業、跨語言、能獨當一面的工具，不需要中文也能用。

## 30 秒安裝

兩條路：線上環境用一行指令安裝；離線或內網環境則改用逐一技能的 symlink（見下方）。

一行指令，把所有技能裝到一台機器：

```bash
npx skills add https://github.com/leoluyi/skills -g -a '*' -y
```

之後更新：

```bash
npx skills update --all
```

接著在 Claude Code／Cursor／Codex 裡直接描述任務，技能的 trigger 會自動載入。例如打「幫我把這段 README 去掉 AI 味」就會叫用 `humanizer-zh`。

離線／內網的替代做法：Claude Code 的技能載入器在 `~/.claude/skills/` 本身是 symlink 時有探索 bug，解法是為每個技能各建一條 symlink：

```bash
git clone git@github.com:leoluyi/skills.git ~/.skills
cd ~/.skills
tools/link-skills
```

`tools/link-skills` 會把每個 `skills/<name>/` 分別連進 `~/.claude/skills/<name>/`（Claude Code、Cursor）與 `~/.agents/skills/<name>/`（Codex、OpenHands），拒絕覆蓋真實目錄，並清掉失效的連結。

<!-- CATALOG:START -->
## 技能目錄

28 個技能、7 個分類。每個技能都標了叫用方式：`model-invoked`（任務命中 trigger 時 agent 會自動載入，也能自己指名叫）或 `user-invoked`（只有你能指名叫）。可看[互動式目錄 ↗](https://leoluyi.tw/skills/)，或直接讀任何一份 [`SKILL.md`](skills/)。

### 繁中寫作

| Skill | 叫用方式 | 做什麼 |
|---|---|---|
| **去除 AI 味（中英雙語）**<br>[`humanizer-zh`](skills/humanizer-zh/SKILL.md) | `model-invoked` | 揪出讓中英文讀起來像機器寫的破綻，改回像人講話的樣子 |
| **台灣正體中文在地化**<br>[`avoid-china-writing`](skills/avoid-china-writing/SKILL.md) | `model-invoked` | 把混進來的陸用語、簡體字和互聯網黑話，改回台灣讀者習慣的正體中文，又不誤傷真正的術語 |
| **把技術術語翻成白話**<br>[`plain-speak`](skills/plain-speak/SKILL.md) | `model-invoked` | 把術語、程式碼、工程長文翻成非技術主管聽得懂、還能複述的一句話 |
| **繁中部落格寫作**<br>[`blog-writing-zh`](skills/blog-writing-zh/SKILL.md) | `user-invoked` | 把筆記、演講或一個題目，寫成有立場、有親身經歷、讀起來像真人的繁中部落格文 |

### 台灣商務公文

| Skill | 叫用方式 | 做什麼 |
|---|---|---|
| **說明提綱**<br>[`briefing-outline`](skills/briefing-outline/SKILL.md) | `model-invoked` | 把厚重的來源文件收斂成一份高空俯瞰的說明提綱，讓主管一眼掌握全貌、需要時再往下鑽 |
| **正式公文結構**<br>[`formal-doc-structure`](skills/formal-doc-structure/SKILL.md) | `user-invoked` | 把粗略需求變成可直接送簽的簽呈、會議紀錄或評估報告，結構跟著讀者的決策需求走 |
| **技術 RFP 撰寫與審查**<br>[`rfp-writing`](skills/rfp-writing/SKILL.md) | `user-invoked` | 站在招標方立場撰寫與審查技術 RFP，砍掉重複章節、附錄灌水與 AI 填充語 |

### 簡報

| Skill | 叫用方式 | 做什麼 |
|---|---|---|
| **簡報顧問**<br>[`deck-consulting`](skills/deck-consulting/SKILL.md) | `user-invoked` | 像顧問一樣一次做一個節點：溝通定位、骨架定形、主張式標題、敘事編排、破題定錨、收束提請、口說轉譯、逐頁診斷，保留跨 session 狀態與每個節點的檔案產出，下一個節點直接接手 |
| **簡報內容撰寫**<br>[`deck-writer`](skills/deck-writer/SKILL.md) | `model-invoked` | 把主題或素材寫成完整的逐頁簡報 Markdown，包含論證、主張式標題、投影片內文、來源註記與講者備註 |

### 文件與設計

跨語言的專業工具，能獨當一面，不需要中文也能用。

| Skill | 叫用方式 | 做什麼 |
|---|---|---|
| **資訊圖表設計**<br>[`infographic-design`](skills/infographic-design/SKILL.md) | `model-invoked` | 設計系統級的說明圖表（時間軸、比較、流程圖），輸出成乾淨、可獨立開啟的 SVG 或單一 HTML 檔案。跨語言通用，為收藏轉發而生 |
| **Diátaxis 知識文件寫作**<br>[`knowledge-doc-writing`](skills/knowledge-doc-writing/SKILL.md) | `model-invoked` | 以 Diátaxis 模型寫工程等級的知識文件（tutorial、how-to、reference、explanation），素材撐得起才寫，缺口據實標出。這套紀律跨領域通用 |
| **視覺化設計與重繪**<br>[`visual-craft`](skills/visual-craft/SKILL.md) | `model-invoked` | 從需求建立結構化視覺化作品，或保留指定內容重新設計既有作品 |
| **第四面牆修復**<br>[`fourth-wall-repair`](skills/fourth-wall-repair/SKILL.md) | `user-invoked` | 移除文件自述、閱讀導引、頁面角色與委託脈絡，同時保留來源引用與實際操作指示 |
| **視覺輸出品質檢查**<br>[`visual-output-qa`](skills/visual-output-qa/SKILL.md) | `model-invoked` | 以單一且無法驗證就不放行的標準，檢查視覺成品的實際呈現 |
| **五歲圖解**<br>[`eli5`](skills/eli5/SKILL.md) | `model-invoked` | 把任何主題變成一頁式 HTML 圖解：畫面大、字少、零術語 |
| **MECE 架構重整**<br>[`mece`](skills/mece/SKILL.md) | `user-invoked` | 拆解問題、重整文件，讓讀者看清楚主要事項與細節歸屬。 |

### 知識管理

| Skill | 叫用方式 | 做什麼 |
|---|---|---|
| **結構化學習迴圈**<br>[`learn-loop`](skills/learn-loop/SKILL.md) | `user-invoked` | 先教後考，筆記你親手寫，它負責查證來源、挑洞、歸檔進 Obsidian |
| **Obsidian 筆記庫**<br>[`obsidian-vault`](skills/obsidian-vault/SKILL.md) | `model-invoked` | 在 Obsidian 筆記庫搜尋、新增與串連筆記，維持 PARA 結構 |
| **陪我想一想**<br>[`discuss-with-me`](skills/discuss-with-me/SKILL.md) | `model-invoked` | 陪你想一個雙方都還沒有答案的問題：先展開選項，標出哪句是查到的、哪句是猜的，再拆掉承重假設，留下一份寫明「什麼會推翻它」的紀錄 |

### 資料救援

跨語言工具，適用任何有 shell 存取權的 agent。

| Skill | 叫用方式 | 做什麼 |
|---|---|---|
| **救回被刪除的 Claude 對話**<br>[`recover-deleted-claude-conversation`](skills/recover-deleted-claude-conversation/SKILL.md) | `user-invoked` | 在 Chromium 快取被清掉之前，把刪除的 Claude Desktop／claude.ai 對話與產出檔案救回來 |

### Agent 工作流

跨語言工具，適用任何能無人值守執行計畫的 agent。

| Skill | 叫用方式 | 做什麼 |
|---|---|---|
| **計畫轉 Goal**<br>[`plan-to-goal`](skills/plan-to-goal/SKILL.md) | `user-invoked` | 在 agent 自己跑起來之前，把粗略的計畫變成有邊界、完成條件機器可驗的 goal，別讓它對著模糊目標燒 token |
| **任務目標訪談**<br>[`goal-definer`](skills/goal-definer/SKILL.md) | `model-invoked` | 把講不清楚的任務訪談成六元素 goal prompt，讓 agent 自己跑好幾個小時也不偏離、不提早收工 |
| **自動駕駛**<br>[`autopilot`](skills/autopilot/SKILL.md) | `user-invoked` | 整份工作交出去：以 subagent 為主力執行、故障自修有次數上限、過驗證閘門後 commit、push、開 PR，全程不回頭問 |
| **全案攤開**<br>[`breakdown`](skills/breakdown/SKILL.md) | `model-invoked` | 先把每個情況完整攤開再評估，把問題拆成只有你能拍板的決策，然後停住等你回答，建議放到最後 |
| **交接文件（存 repo）**<br>[`handoff-repo`](skills/handoff-repo/SKILL.md) | `user-invoked` | 把對話整理成交接文件，存在 repo 內會自動 ignore 的 .handoff/，再印出路徑給下一個 agent 接手 |
| **給我選項**<br>[`options`](skills/options/SKILL.md) | `user-invoked` | 把懸而未決的問題改成可點選的選項重問一次，之後整段對話遇到方向決策都給你點 |
| **品味蒸餾**<br>[`taste-distiller`](skills/taste-distiller/SKILL.md) | `model-invoked` | 從你退掉、重寫 AI 產出的實例裡挖出背後的標準，蒸餾成可重複使用的 1-5 分 rubric，同時給 Markdown 和 evaluator 用的 JSON |
| **開發者技術規格工作流**<br>[`developer-spec-workflow`](skills/developer-spec-workflow/SKILL.md) | `model-invoked` | 把初始需求逐題問清楚，收斂成一份開發者技術規格、一套可執行 sample 與 end-to-end 證據 |
<!-- CATALOG:END -->

---

## 開發

Clone 這個 repo，接進 Claude Code 做本機開發：

```bash
git clone git@github.com:leoluyi/skills.git ~/.skills
cd ~/.skills
tools/link-skills
```

### 目錄結構

```
.
├── README.md
├── README.zh-TW.md    # 繁體中文 README
├── CLAUDE.md          # 硬規則（永遠載入）——禁止事項
├── engineering-guidelines.md     # 完整撰寫指南
├── CONTRIBUTING.md    # 如何貢獻（英文＋繁中）
├── backlog.md         # repo 層與 tools/ 的待辦（單一 skill 的待辦在 skills/<name>/backlog.md）
├── skills/            # 上架技能——每個是一個 SKILL.md 資料夾
├── docs/              # GitHub Pages 網站（互動式目錄）
└── tools/             # repo 腳本
```

### 工具

| 腳本 | 用途 |
|--------|---------|
| `tools/new-skill <name>` | 建立新技能骨架（SKILL.md ＋ eval 範本 ＋ 下一步提示）。 |
| `tools/link-skills` | 為每個技能建立 symlink，連進 `~/.claude/skills/`（Claude Code、Cursor）**與** `~/.agents/skills/`（Codex、OpenHands）。離線／內網替代做法。 |
| `tools/archive-skill <name>` | 用 `git mv` 把技能（含 evals）搬進 `_archive/`。**執行後會直接 commit。** |
| `tools/usage-report [days]` | 統計 `~/.claude/projects/` transcript 裡的技能觸發次數。預設 90 天。 |
| `tools/eval validate <name> \| --all` | 純靜態驗證 eval fixture 與可選設定，不呼叫模型。 |
| `tools/eval trigger <name>` | 依 `evals/trigger-queries.json` 檢查 description 呼叫邊界。 |
| `tools/eval quick <name> [--ids ...]` | 對代表案例做快速單臂回歸檢查。 |
| `tools/eval gate <name> --baseline REF` | 使用 baseline cache 的 adaptive blind A/B 回歸閘門。加 `--ids` 可做受限一輪診斷。 |
| `tools/check-eval-labels <name> \| --all` | 唯讀的 eval 標籤衛生檢查：`evals.json`／corpus 用到的規則名稱都要對得上真實規則，corpus 的引文片段要是原文的精確子字串。需 `evals/label-check.json` 才啟用。 |
| `tools/check-invocation <name> \| --all` | 唯讀的呼叫模式檢查：每個技能都要有 `agents/openai.yaml`，且兩套 harness 的宣告一致（`disable-model-invocation` 對 `policy.allow_implicit_invocation`）。全 repo 適用，不需啟用宣告。 |
| `tools/annotate-evals <name> [--ids 15,18-20]` | 盲判讀：把 case 的引文剝掉 expectation 與規則名後呈現，收 1-4 的 AI 指數與一句理由，寫進 `evals/annotations.json`。帳本再渲染進 `evals/judged-cases.md` 的 `annotate:begin/end` 區段；`--check` 在渲染過期時 exit 1。 |
| `tools/build-catalog` | 從 `skills/*/catalog.md` 重新產生 `docs/index.html`、`docs/skills.json`，以及兩份 README 的技能目錄表格。 |
| `tools/package-for-claude-app [<name>... \| --all \| --list]` | 把技能打包成 `dist/<name>.zip`，供 Claude app（Desktop／claude.ai）上傳。不帶參數會開選單。詳見 [tools/README.md](tools/README.md)。 |

硬規則、永遠載入的部分在 **[CLAUDE.md](CLAUDE.md)**。完整撰寫指南（結構、frontmatter 陷阱、命名、可攜性、測試紀律）在 **[engineering-guidelines.md](engineering-guidelines.md)**。想貢獻的話，請先讀 **[CONTRIBUTING.md](CONTRIBUTING.md)**。

## 授權

[MIT](LICENSE) © Lu Yi。建構於第三方作品的個別技能各有自己的 `LICENSE`／`NOTICE`，並列於下方鳴謝。

## 來源與鳴謝

部分技能立基於既有作品，署名與授權如下：

- **[speak-human-tw](https://github.com/Raymondhou0917/speak-human-tw)** — Raymond Hou（雷蒙三十）（MIT）。`humanizer-zh` 的六步驟工作流程與保護清單機制改編自此專案；其翻譯腔條目也啟發了該技能與 `avoid-china-writing`（陸用語對照表）的部分台灣用語條目，這些規則條目均為自行改寫，非照抄原文。另外，`humanizer-zh` 的測試語料（`evals/evals.json` id 15-54）逐字改編了 40 則測試案例並標明出處，見 [`skills/humanizer-zh/NOTICE`](skills/humanizer-zh/NOTICE)。
- **[humanizer](https://github.com/blader/humanizer)** — Siqi Chen（MIT）與 **[x-skills](https://github.com/sergebulaev/x-skills)** 的 `x-humanizer` — Sergey Bulaev（MIT）。`humanizer-zh` 的英文層由兩者的模式清單蒸餾而來：規則重新推導、重新歸入該技能自己的缺陷分類並改寫，未逐字沿用任何原文。
- **[avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing)** — Conor Bronsdon（MIT）。`humanizer-zh` 在 v1.5.0（含）以前的英文偵測層逐字沿用此專案；該層已於 v2.0.0 移除，現行技能不再含其內容，此處保留署名以誌來歷。
- **[Diátaxis](https://diataxis.fr/)** — Daniele Procida（[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)）。`knowledge-doc-writing` 以 Diátaxis 四型模型（tutorial／how-to／reference／explanation）為結構主軸；框架本身為 Procida 所有，`skills/knowledge-doc-writing/research/` 下的蒸餾筆記為衍生內容，以 CC BY-SA 4.0 釋出。
- **frontend-design** — Anthropic（Apache-2.0）。`infographic-design` 改編其部分內容，詳見 [`skills/infographic-design/NOTICE`](skills/infographic-design/NOTICE)。
