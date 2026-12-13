# Design notes - handoff-repo

This file records provenance and design rationale; the runtime file (`SKILL.md`) does not carry them.

## Upstream

Forked from mattpocock/skills `skills/productivity/handoff/SKILL.md` at commit `b2fb44151ea2afdfc7a15b5928eff495285e2dc4` (https://github.com/mattpocock/skills).
The upstream LICENSE (MIT, Copyright (c) 2026 Matt Pocock) and the SKILL.md at that commit were read from GitHub on 2026-12-13; the SKILL.md matched the copy previously installed by the skills CLI.
The upstream body is reproduced near-verbatim under "Write the document", so the full MIT text ships in `NOTICE`.
The pinned commit is also recorded in the `metadata.upstream` frontmatter map, so a later diff against upstream starts from a known point.

To pull upstream changes: diff the upstream SKILL.md at the new commit against the pinned one, port the changes into "Write the document", then bump `metadata.upstream.commit` and the commit in `NOTICE`.

## What changed and why

Upstream saves the document to the OS temporary directory, explicitly not the workspace.
That suits its workflow, where a handoff is a disposable bridge to another directory, harness, or colleague, and durable state lives in specs and tickets.
This fork saves inside the workspace because the owner wants handoffs findable from the repo and surviving across days; macOS may purge `$TMPDIR` on reboot.

Location choices:

- Repository root via `git rev-parse --show-toplevel`, current directory outside git, so running from a subdirectory still lands in one predictable place.
- `.handoff/` ignores itself through its own `.gitignore` containing `*`. This needs no edit to the project's `.gitignore`, no commit, and no global excludes file, so it holds in any clone, harness, or machine.
- Timestamp plus topic slug in the file name, so parallel tasks in one repo never overwrite each other.
- The absolute path is printed last because nothing passes it between harnesses automatically; the user copies it into the next session.

## Name

The fork is named `handoff-repo` after where it writes (the repository), so it installs beside upstream `handoff` without colliding.
"here" was rejected because the skill resolves the repository root rather than the current directory.
Upstream `handoff` may stay installed through the skills CLI as a diff reference; this skill's name never matches the CLI-managed one, so `npx skills update` cannot overwrite it.

## Validation status: INCONCLUSIVE, accepted by the owner

Local checks pass: three eval cases with 13 expectations, matching invocation declarations in both harnesses, and a consistent generated catalog.
The upstream fork point `b2fb441` was the gate baseline, not vanilla; the vanilla gate was not run.
The expectations were written by the same author as the skill, so the gate is a regression guard and not evidence that the fork beats upstream on user value.
The self-ignoring `.handoff/` behaviour was checked once by hand in a scratch git repository: `git status --porcelain` stayed empty with a handoff file present.

Gate results, six rounds each, 0 runner or grader errors:

1. First run: INCONCLUSIVE with 8 confirmed improvements and 1 non-critical confirmed regression (`dated-staleness`, baseline ahead in 5 of 6 rounds).
   The staleness instruction sat in its own paragraph away from the file-writing step.
2. After moving the instruction into the file-writing step: INCONCLUSIVE with 8 confirmed improvements, 0 confirmed regressions, and 3 unresolved differences.
   The gate output did not name the unresolved expectations and they were not investigated further.

The repository rule treats unresolved differences as a human decision.
The owner accepted this result on 2026-12-13 given no confirmed regression and the intended behaviour change.
