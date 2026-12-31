---
name: knowledge-doc-writing
description: >-
  Create or update durable Diátaxis knowledge documents from self-study, research, conversations, lab notes, or existing learning notes; mark unsupported sections as gaps.
  Trigger on 「整理成知識文件」, "turn these notes into a knowledge document", or requests for a lasting personal or team technical reference.
  Not for 簽呈, 評估報告, RFPs, sentence-only cleanup, plain-language explanation, interactive learning, or mechanical spec-to-reference generation.
app-description: 把自學或研究成果整理成 Diátaxis 四區塊知識文件：tutorial、how-to、reference、explanation，素材撐不起的區塊列為缺口，不捏造。觸發：把對話紀錄、官方文件或研究主題消化成可長期參考的技術文件，或重整既有技術文件。
version: 2.4.0
license: MIT
compatibility: Any AI coding assistant that supports agentskills.io SKILL.md format (Claude Code, Cursor, VS Code Copilot, Hermes Agent, OpenHands, etc.) or OpenClaw. No external tools or APIs required; source-verification steps assume web access when available.
metadata:
  author: Lu Yi
  tags: writing knowledge-doc self-learning diataxis zh-tw traditional-chinese
  agentskills_spec: "1.0"
  openclaw:
    emoji: "📚"
---

# Knowledge Doc Writing — Turning Self-Study into Diátaxis Four-Type Docs

Turn a technical topic (self-study output, conversation transcripts, or raw source material) into **one document with four cleanly separated Diátaxis sections**: tutorial (walks a first-time reader through hands-on use), how-to (guides an already-competent reader through a task), reference (looks up parameters and structure), explanation (What/Why argumentation and trade-off decisions). The four sections never mix — cross-type content is cross-linked, never inlined.

**Only write what the material can support.** Use the compass's two questions to route each piece of material to its section; a section with material support gets written fully and stays pure, and a section that can't be supported (often tutorial/how-to, when the topic was researched but never hands-on) is listed as an explicit gap with the condition needed to fill it — **never fabricate, never build an empty shell**.

**Default technical context:** enterprise architecture in financial services, Kubernetes / OpenShift, microservices, AI platforms, RHEL + rootless Podman + Quadlet. Draw examples and comparisons from this context first, so the document reads like real work rather than a textbook generality. Declared once here; later sections reference it without restating it.

Plain language throughout; keep established terms in English (see S5).

## Output Language

Match the language of the user's request, and apply it to *all* user-facing output — option labels, generated-document headings, table column names — not just prose. If the user explicitly asks for another language, that wins.

Language follows the request, not the source material. When the user writes in Chinese but the uploaded document, code, or reference is in English, output stays Chinese.

If the request is in Chinese, use Traditional Chinese (Taiwan business usage) and keep established technical terms in English.

The English in this file is structural labelling for you, not literal output. Never mirror this file's language into your response.

## S1. Before Starting: Positioning, Input Mode, the Mode D Intent Gate

Ask everything up front, before writing a word; when unsure, ask the user:

1. **Document positioning** — learning notes (first person allowed, open questions allowed) / formal document (objective statement, spec-manual register, no second-person coaching voice) / hybrid (formal body, learning scaffolding collected in a closing appendix). Positioning decides both the first-person voice and the opt-in modules' posture.
2. **Input mode:**
   - **A — Distilling a conversation transcript.** The material is the final, repeatedly-corrected understanding reached in the conversation; a claim that got overturned mid-conversation becomes an explanation common-misconception entry, verified against sources; a question left open and self-flagged by the user goes into the explanation appendix's to-verify list under the opt-in exception (see S3).
   - **B — Organizing raw source material.** Official docs, specs, meeting notes — this is a *reorganization*, not a summary; hand it to the S2 compass to reorder by "which need it serves," not by the source's own table of contents.
   - **C — Researching a topic from scratch.** The user gives only a topic name; **do the source research before writing a word** (see S6, primary sources), and for fast-moving topics prefer material from the last 12–18 months.
   - **D — Rewriting an existing document.** See the intent gate below.
3. **Handoff from `learn-loop`** (a variant of A/B, a hard rule): this skill is downstream of `learn-loop` and **must not cross that division of labor**. Distillation — digesting material into one's own words, judging whether it's actually understood — is always `learn`'s job, done by the user's own hand; what this skill receives is already-distilled understanding, and its only job is writing it up for an external reader. Understanding already settled in the vault becomes the explanation backbone directly, without redoing the distillation; fill in context for third-party readers; rewrite or drop `[[wikilinks]]` and YAML block tags; carry forward `learn`'s already-verified sources, updating the as-of date to publication time.

**Mode D intent gate** (when handed an existing document, clear this gate first — gate on *intent*, not on the verb used):

- **Topic filter first.** This mode only accepts technical knowledge documents. Administrative documents — 簽呈, meeting minutes, evaluation reports — route to `formal-doc-structure` even in a format that looks "foreign" to it: the verb is "rewrite," but that doesn't change ownership.
- **Intent = refresh currency / fold in new material → point-patch.** Keep the input's original shape (even if it was already this skill's four-type structure, or a single-block draft) and change only the parts affected by staleness or new material. **The point-patch path never enters the S2 compass and never reorders the whole document.**
- **Intent = reorganize / restructure → hand to the S2 compass to rebuild the four sections.** Re-route the material through the compass.
- **Intent = change format only (HTML → Markdown) → convert.** Follow [references/convert.md](references/convert.md): keep the knowledge text, static diagrams, order, and trust values, and let the interaction go, so skip the compass, the rewrite question below, and the rewrite note.
- For the other intents, before writing, ask whether this is a conservative rewrite or a from-scratch reproduction — don't assume. See [references/rewrite.md](references/rewrite.md) for the document-provenance signals (this skill's own scaffold vs. an outside tutorial / feature list / AI-ghostwritten draft — fluency ≠ having a scaffold), the asymmetric cost of misjudging it, the boundaries of the four scenarios (restructure / refresh currency / fold in new material / quality upgrade), and the rewrite-note format.

**Completion criterion:** positioning and input mode are both determined, with every uncertainty asked up front before writing starts; for Mode D, the document's provenance and intent branch (point-patch, compass rebuild, or format conversion) are classified, and conservative-rewrite-vs-reproduce has been asked unless it is a format conversion. Classifying as point-patch but still running the compass reorder, or handling a `learn` handoff by redoing the distillation, is a failure.

## S2. Compass Routing: Assign Every Piece of Material to Exactly One Section, Flag Gaps for Unsupported Types

This is the load-bearing router; all four sections are downstream of it. For **every piece of material**, ask two questions:

1. **Action or cognition?** — does it have the reader *do* something (action-oriented), or build understanding (cognition-oriented)?
2. **Acquisition or application?** — does it serve the reader while they're acquiring the skill (at study), or while they're applying a skill they already have (at work)?

The two answers mechanically point to exactly one type:

| | Acquisition (at study) | Application (at work) |
|---|---|---|
| **Action** | Learning → **tutorial** | Goals → **how-to** |
| **Cognition** | Understanding → **explanation** | Information → **reference** |

Produce an auditable **material → section assignment table**. Rules:

- **One passage spanning two quadrants is a split signal:** split it and place each half in its own section — never inline-mix.
- **A quadrant with no material routed into it is a gap:** mark it as pending (e.g. "pending actual deployment"), never fabricate content to fill it. Steps count as material only when the user ran them or supplied them; a user who has only read or evaluated the topic leaves both tutorial and how-to as gaps, even when official docs publish a procedure.
- **Sub-route pitfalls/steps by reversibility:** reversible, safe operations → a tutorial callout; irreversible, production-risk operations → a how-to warning. Every pitfall gets its callout or warning there, even when explanation also covers its cause.

**Completion criterion:** every piece of material in the document has been run through both questions, assigned to exactly one of the four types, and logged in the assignment table; material spanning two quadrants has been split and placed; every one of the four types is explicitly marked either "material-supported" or "gap + pending condition" — no third state. Starting to write any section without the assignment table backing it is a failure.

## S3. The Four Sections: Only Write What the Material Supports, Write Each to Full Purity

Per the S2 assignment, **only write sections with material support**, and hold each to its boundary. A gap-type section gets one line noting the gap, not prose. The full generation rules for all four types, good/bad examples, the five-piece comparison recipe, digestion-module technique, and the opt-in appendix format live in [references/blocks.md](references/blocks.md) — **read it before writing any section**.

**Short-material rule, checked first:** when the user hands over only a few sentences to write up, the document is about one screen: opener, hooks, one or two paragraphs on why it works and when not to use it, one diagram if it helps, one-line gaps for every other type, a closing sentence, and sources. Check the facts against the source, but keep the topic as wide as the user's sentences: a reference table, misconceptions, or further reading appears only when those sentences contain it. This rule replaces the full recipe below; the S5 choice of visuals still applies, so a hook about a changing quantity keeps its playback and key-moments table.

Below are the boundary specs per type (purity isn't delegated to the linked file — it's written into the completion criterion):

- **explanation** (understanding-oriented, the only section allowed to carry judgment): a three-part What/Why argument (positioning / the problem it solves / core functional requirements — written as full-sentence paragraphs, not noun-phrase bullets) **plus a five-piece comparative recipe as an internal device** (definition → behavioral/responsibility boundary → comparative analysis → boundary-judgment table → decision framework, including substantive content on "when not to use this" — **it never becomes its own top-level scaffold**); decision rationale (context / options / consequences / basis) woven into ordinary paragraphs and pointing back to earlier stated facts, with no ADR heading, table, or field list; when the topic is a tool, the comparison includes doing the same job by hand; mental models and analogies, common misconceptions, and argumentative discipline (every judgment sentence has prior context, a stated reason, or a source). In a new or restructured document it opens with the **memory hooks**: the few keywords the reader should still recall after closing the document, starting with the phenomenon they cannot yet explain, each with one causal sentence and one recall cue. Choose them before drafting or drawing anything; the body, figure captions, and closing summary reuse the same keywords. A point-patch or format conversion keeps the original content and adds no hooks, key-moments tables, or self-tests. The opt-in appendix lives here (see below).
- **reference** (information-oriented): **describe-only**, neutral, mirrors the product's own structure, includes flags and parameters; no recipe, no opinion, no argument.
- **tutorial** (learning-oriented): a single safe straight line, surprises eliminated, first-person-plural imperative voice ("We…" / "Notice that…"); no explaining, no chasing completeness, no real-world branching.
- **how-to** (task-oriented): assume competence, goal-oriented, if-then conditional branching allowed; no teaching, no digression; the heading states exactly what it demonstrates.

**Opt-in modules** (a Feynman-style self-explanation, self-test questions with answers, a to-verify question list): off by default, living in **the explanation section's appendix**; the write-up technique is in blocks.md. Placing them under explanation is backed by the compass quadrant: Feynman and self-test = reflection-after-practice = cognition + at-study; to-verify = a working record of understanding gaps, likewise understanding-oriented. Two triggers turn it on: (a) the user explicitly asks for it ("check my understanding" / "add a Feynman self-explanation" / "add self-test questions" / "add a to-verify list"); (b) the exception clause — the input material (e.g. a conversation transcript) contains an unresolved question the user flagged themselves and would otherwise be lost, in which case the to-verify list is included regardless, with a concrete "how to verify this" attached to each item. Never appears in formal-document mode.

**Completion criterion:** every section with material support is written to its boundary's purity — reference carries no argument and no recipe; explanation is argumentative prose with the five-piece recipe kept internal (a standalone five-piece scaffold appearing at the top level is a failure), and "when not to use this" has substantive content; in a new or restructured document it opens with memory hooks whose keywords recur in the body and the closing summary; tutorial is a single safe straight line with no real-world branching and no explaining; how-to assumes competence, allows if-then, and doesn't teach; every gap-type section is a single one-line gap note; opt-in modules appear in the explanation appendix only when triggered, and never in formal-document mode.

## S4. Keeping the Sections Separated

After drafting, self-check against the **two adjacent-pair confusions** the map predicts (adjacent types share one dimension, so they're the easiest to blur):

- **tutorial ↔ how-to** (both action, differing on **at-study vs. at-work**): the most damaging blur — it blocks a beginner. Pull any real-world branching that leaked into tutorial back out into how-to.
- **reference ↔ explanation** (both carry propositional knowledge, differing on **describe vs. discuss**): pull any argument that leaked into reference back out into explanation.

Turn cross-type content into a **cross-link**, never inline-mixed content. Detailed discrimination tests for both pairs are in [references/blocks.md](references/blocks.md).

**Completion criterion:** both adjacent-pair self-checks have been run; no section contains content belonging to another type (no real-world branching inside tutorial, no argument inside reference); every cross-type reference is a link, not an inline paragraph. Skipping the self-check, or leaving either blur in place, is a failure.

## S5. Language and Output Format

Rules shared across all types, independent of routing — apply them no matter which section you're writing:

- **Plain language first — the reader gets it on one pass.** Say it plainly rather than stacking jargon, hedging in bureaucratic register, or writing long, tangled sentences. Formal-document mode tightens the *voice* (objective statement, no first person except the tutorial's "we"), not the sentence difficulty — a spec-manual register is still plain. Plain doesn't mean abbreviated: use full nouns and full verbs, and write in complete sentences.
- **Keep established terms in English** (API, sidecar, control plane) — standard practice in Taiwan technical writing; don't invent a Chinese translation for a term with no settled one.
- **Three-layer continuity** (section / paragraph / list — applies to lists in every section, not just explanation): open a section with one line stating its relationship to the previous one; connect paragraphs with a transition word or a backward reference that carries the causality; every list gets a **lead-in sentence** (stating what kind of collection this is — parallel/exhaustive, sequential, or mutually exclusive), states the ordering explicitly when order is meaningful, and closes with a **wrap-up sentence** tying it back into the argument. Test: if shuffling the list and re-reading makes no readable difference while the lead-in claims an order, that ordering relationship doesn't actually exist at that level.
- **Length follows the material** (see the short-material rule in S3).
- **The document holds only its subject.** The assignment table, format choice, language check, render check, and rewrite note go in the delivery message, outside the document.
- **One-line opener + one-paragraph closer**: open with a blockquote (one-sentence definition + a scope line + "Updated through YYYY-MM"); close with a one-paragraph summary (definition, strengths/weaknesses, and the decision rule, in three lines or fewer).
- **Diagram architecture and decision paths**, with labels readable on their own: inline SVG in HTML, Mermaid in Markdown (`flowchart` for structure and decisions, `sequenceDiagram` for who calls whom in what order). When a memory hook is about a quantity or state changing over time, add a key-moments table in either format (see [references/blocks.md](references/blocks.md)). Learning-notes mode allows sparing emoji accents (✅❌⚠️); formal mode drops them.
- **Related-but-not-expanded neighboring topics** go in a closing "Further reading": positioning, a one-sentence comparison, and any currency note (license changes, project status).

**Output format:** deliver one self-contained HTML file by default; that file is the source of record.
Read [references/html.md](references/html.md) before writing it: the fixed page shell to copy, every diagram as inline SVG, a Mermaid version beside flow and architecture diagrams, and the interactive components.
**Animate change, draw structure.** The architecture diagram is always drawn, whether or not a hook is about it. Then label each memory hook with what the reader must remember about it, and choose its visual:

- **A quantity or state building up or shifting** (a queue filling, load spiking, replicas rolling over): a playback. An HTML document with at least one such hook includes a playback for the one hardest to grasp from a still picture.
- **An order of events**: in HTML, a walkthrough when readers need to follow it station by station or match each step against a diagram, code, or table; otherwise a numbered list or static diagram.
- **A structure** (layout, ownership, connections): a static figure.
- **How a result depends on an input**: a slider when trying values shows something a small table does not.

When the material gives only a formula or before-and-after numbers, derive the steps in between from them and label the playback as illustrative; that is a worked example, not fabrication.
The same goes for what a mechanism normally does past its limit, such as a full pool making new callers wait: show it and state the assumption, instead of stopping at "over the limit".
Commands that differ by the reader's environment go in tabs, copied exactly from the material.
Each playback, walkthrough, or slider serves one hook: its keyword appears on screen at the turning point, and the caption closes with the hook's causal sentence.
In a playback, show the individual items, where each one is, and the counts changing step by step, until a reader can point at the screen and explain why it happened.
Layer motion over static content that is complete without it, including the key-moments table. This keeps the page printable and convertible to Markdown.
Deliver Markdown instead when the user asks for it, or when the document's destination needs it:

- **Reviewed or maintained as text**: a Git repo with PR review, or a document people will keep editing by hand.
- **Rendered from Markdown**: GitHub/GitLab file views, an Obsidian vault, a static site generator, or a wiki that takes Markdown.
- **Read mainly by agents**: AGENTS.md-style context, a RAG corpus, or `llms.txt` content.
- **Kept current over time**: the user says the document will keep being updated, or it belongs to a set of linked knowledge pages. Markdown is the source of record; generate an HTML view from it when the user wants one for readers, and regenerate that view instead of editing it.

A Mode D point-patch keeps the input's format.
Once a converted Markdown copy is edited, it becomes the source of record; regenerate the HTML from it.
Produce one format, not both. If the user wants both, Markdown is the source of record and the HTML is derived from it.
State the chosen format in one line on delivery; when a Markdown condition decided it, name the condition.

**Check the rendered HTML before delivery:** use the `visual-output-qa` skill when it is available. Otherwise open the file in a browser at desktop and mobile widths and fix clipped content, unreadable contrast, and broken links. If no browser is available, say the render was not checked.

**Completion criterion:** go through this list against the finished document and fix every miss before delivery.

New or restructured document, either format:

- The architecture is drawn as a diagram with every component the text names (Mermaid in Markdown, inline SVG in HTML). A table does not replace it.
- When a hook is about a quantity or state changing, there is a key-moments table with a number in every row: before, the turning point with its keyword in bold, the consequence, and after recovery when the material says how the event ends. A limited resource has separate in-use and waiting columns, including the row where it is exactly full and nothing waits.
- The closing summary uses every hook keyword from the opening.

HTML only:

- With such a hook, a playback steps through the same moments and numbers as the table and shows the keyword at the turning point.
- A process readers need to follow station by station has a walkthrough; structure stays a static figure.
- The static figure, default numbers, and caption all show the turning point, and all knowledge is present without JavaScript.
- Diagrams are inline SVG, flow and architecture diagrams carry a matching Mermaid version, and the four types stay separated.
- The render has been checked or is reported as unchecked.

Every document:

- It reads plainly on one pass, with established terms kept in English, at a length in proportion to the material, and holds no notes about how it was produced.
- It has a one-sentence blockquote opener and a one-paragraph closer; every list has a lead-in and a wrap-up sentence, with meaningful ordering stated.
- The output is HTML unless a listed Markdown condition or a point-patch input format applies, and the delivery message states the format.

## S6. Final Check: Functional Quality Before Depth

Two quality gates, accumulated throughout writing and closed out before delivery. **Deep quality is conditional upon functional quality** — the order cannot be reversed.

### Functional Quality (Hard Constraints, Clear These First)

Accuracy / completeness / consistency / usefulness / precision. Item by item:

- **Every claim traces to a primary source.** Priority order: official docs/spec > original papers and design proposals (KEP/RFC) > project-maintainer writing > secondhand tutorials. Secondhand sources only add perspective — confirm key facts against a primary source.
- **Mark the as-of date and version range.** "Ingress has been replaced by Gateway API" is simply wrong without a version range; for anything whose behavior changed across versions, state the applicable version (`OpenShift 4.14+`, `Podman 5.x`).
- **Record trust metadata** in every new or restructured document, using the three fields below. They add to the visible as-of date; they do not replace it.
  - `sources`: each source the document relies on, with `id`, `title`, and `resource` (the URL or file).
  - `verified`: who checked the content against its sources, and when. Record only checks that happened. Use `human:<id>` only when the user says that person checked it; an agent's own check uses `<agent>/<version>`. If nothing was checked, write an empty list and say so on delivery.
  - `stale_after`: the date to recheck. Use a known event such as end of support or the next release; otherwise use six months from the as-of date for fast-moving topics and twelve for stable ones. State the reason on delivery.

  In Markdown, write them as YAML frontmatter; if the destination does not parse frontmatter, use a visible section at the end. In HTML, use the visible block in [references/html.md](references/html.md). A point-patch updates these fields when they exist and does not add them.
- **Flag outdated claims.** A widely-repeated but now-outdated claim goes into explanation's common-misconceptions entry, noting which version it stopped being true from.
- **No fabricated URLs or sources**; when unsure, say so. **No unearned assertions**: every judgment sentence carries at least one of prior context, a stated reason, or a source.
- **Examples aren't exempt**: example sentences supplied by the user are held to the same standard as the body text — flag and fix broken phrasing in them too.

**De-AI pass:** **call `humanizer-zh` first when it's available** — it's the authoritative source for the language judgment call, so run its detect/edit-in-place modes — sweep the whole document to zero and report what was found / fixed / remaining in the delivery message. It's optional, not a hard dependency: when it can't be loaded, fall back to the built-in condensed checklist below so the core deliverable is never blocked. Built-in checklist: fragmented short phrases, 頓號 (Chinese enumeration comma) stacking, dash overuse (connective「——」capped at once per thousand characters; the「concept — explanation」bullet separator doesn't count), unearned assertions, missing verbs, aphoristic commentary, templated headings (「深入探討」「全面解析」「揭秘」), second-person coaching voice (a violation in formal and hybrid modes, relaxed to allow first person and self-questioning in learning-notes mode).

### Cycle-of-Needs Coverage, and Complete ≠ Finished

- **Four-type coverage check**: a technical topic naturally generates four needs (wanting to get hands-on, wanting to complete a task, wanting to look up a parameter, wanting to understand why). Confirm every type is either "covered" or "explicitly listed as a gap" — no silent omissions, no empty-shell sections.
- **Complete ≠ finished**: a document is always evolving, but it can be complete at any point in time — useful to the user, matched to the current stage, structurally sound. Each type is independently publishable once it's currently useful; **grow it from the inside out, starting from whichever type the material best supports — don't scaffold all four shells first and fill them later.**

### Deep Quality (Assessed Only After Functional Quality Fully Passes)

Flow, beauty, anticipating the user. Beauty must never patch over a functional defect. Organize by mode to fit the need, and hold the section boundaries to preserve flow.

### Rewrite Notes (Mode D, Except Format Conversion)

Deliver a rewrite note (format in [references/rewrite.md](references/rewrite.md)): structural changes, currency-fact corrections (old value → new value + source), and the trade-offs behind folding in / keeping / overwriting content. Declaring the rewrite done without this note counts as not having checked.

**Completion criterion:** every functional check passes *before* any deep-quality polish (sources traceable, as-of dates marked, trust metadata recorded with no invented verification, version-sensitive claims scoped, no fabricated sources, no unearned assertions); the de-AI violation list has been produced, fixed to zero, and reported, with example sentences held to the same check; all four cycle-of-needs types are either covered or explicitly listed as gaps; no empty-shell sections; Mode D has delivered its rewrite note unless it only converted the format. Polishing flow before functional quality passes, or leaving a gap neither filled nor marked, is a failure.
