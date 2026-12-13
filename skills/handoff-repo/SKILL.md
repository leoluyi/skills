---
name: handoff-repo
description: >-
  把目前對話整理成交接文件，存在 repo 內且不進版控，讓下一個 agent 接手。
  Compact the current conversation into a git-ignored handoff document inside the repo for another agent to pick up.
version: 0.1.0
license: MIT
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
compatibility: Any AI coding assistant that supports agentskills.io SKILL.md format (Claude Code, Cursor, VS Code Copilot, Hermes Agent, OpenHands, etc.) or OpenClaw. Uses git when available; works without it.
metadata:
  author: Lu Yi
  tags: agent-workflow handoff context session continuity
  upstream:
    source: https://github.com/mattpocock/skills
    path: skills/productivity/handoff/SKILL.md
    commit: b2fb44151ea2afdfc7a15b5928eff495285e2dc4
    license: MIT, Copyright (c) 2026 Matt Pocock
---

# handoff-repo

## Output Language

Match the language of the user's request, and apply it to *all* user-facing output, including the handoff document's headings, not just prose. If the user explicitly asks for another language, that wins.

Language follows the request, not the source material. When the user writes in Chinese but the uploaded document, code, or reference is in English, output stays Chinese.

If the request is in Chinese, use Traditional Chinese (Taiwan usage) and keep established technical terms in English.

The English in this file is structural labelling for you, not literal output. Never mirror this file's language into your response.

## Write the document

Write a handoff document summarising the current conversation so a fresh agent can continue the work.

Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

## Where it lands

Save the working copy inside the workspace, never committed:

1. The base directory is the root of the checkout the next session will resume in.
   Run `git rev-parse --show-toplevel` from that checkout, defaulting to the current checkout unless the user identifies another.
   Outside Git, use the current working directory.
   If the intended checkout is unwritable, report the blocker.
2. Write to `<base>/.handoff/<YYYYMMDD-HHMM>-<short-kebab-topic>.md`, so parallel handoffs from the same repo never overwrite each other.
   The document's first lines state the date and time you wrote it, and tell the next agent that every claim was true then but may have moved on: check any state (branches, PRs, issues) before acting on it.
3. If `<base>/.handoff/.gitignore` does not exist, create it containing the single line `*`. The directory then ignores itself in any clone, on any machine, without touching the project's own `.gitignore` or relying on a global excludes file.
4. If the user wants the handoff to survive removal of a linked worktree, also save a copy in a persistent, writable location outside that worktree.
   Use the user's destination or an established, authorized local handoff location.
   Use an unused filename for the copy.
   Check that the copy exists and sits outside version control or is Git-ignored.
   If no suitable destination is available, keep the worktree copy, report that retention is pending, and ask for a writable destination.
5. In the reply, tell the user where to start the next session.
   For a linked worktree, report the retained copy's path if you made one.
   If the only copy is in the worktree, tell the user that removing the worktree removes the handoff.
   End the reply with the absolute path to the workspace handoff Markdown file on a line by itself.
   Use the retained copy on that line only if the worktree will be removed before the next session.

Done when the workspace file exists, `git status --porcelain` (inside a repository) lists nothing under `.handoff/`, any requested retained copy has been verified, and the last line is the absolute path to open.
