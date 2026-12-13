---
emoji: "🤝"
category: agent-workflow
order: 4
languages: [en, zh-TW]
tags: [handoff, session, context, continuity, gitignore]
title:
  en: "Handoff Repo"
  zh: "交接文件（存 repo）"
tagline:
  en: "Compact the conversation into a handoff document saved in the repo's self-ignoring .handoff/ folder, then print its path for the next agent"
  zh: "把對話整理成交接文件，存在 repo 內會自動 ignore 的 .handoff/，再印出路徑給下一個 agent 接手"
whenUse:
  en: "When you are about to clear context, switch harness (say Codex to Claude Code), or pause work for days and want the next session to pick up from one file in the repo."
  zh: "準備清掉 context、換 harness（例如 Codex 換 Claude Code），或工作要停好幾天，希望下一個 session 從 repo 裡一個檔案接手時使用。"
whenNot:
  en: "Not for durable decisions or plans (write a spec or ADR), not for design-to-engineering handoff specs, and not for handing work to someone on another machine without moving the file."
  zh: "不要用於：要長期保存的決策或計畫（寫 spec 或 ADR）、設計交給工程的規格文件、以及不搬檔案就交給另一台機器上的人。"
highlights:
  en:
    - "Lands at <repo root>/.handoff/<timestamp>-<topic>.md, falling back to the current directory outside git"
    - "Creates .handoff/.gitignore with '*', so the folder ignores itself in any clone without touching the project's .gitignore"
    - "Opens with a dated staleness warning and references specs, plans, and issues by path instead of copying them"
    - "Prints the absolute path last, ready to paste into the next session in any harness"
  zh:
    - "存到 <repo root>/.handoff/<時間戳>-<主題>.md，不在 git repo 內就放目前目錄"
    - "建立內容為 '*' 的 .handoff/.gitignore，資料夾自己 ignore 自己，不動專案的 .gitignore"
    - "開頭寫明撰寫時間並提醒狀態可能已變，spec、計畫、issue 以路徑引用不重抄"
    - "最後印出絕對路徑，貼進任何 harness 的新 session 就能接手"
---
