---
title: Notebook Notes Template
type: template
tags:
  - template
  - notes
  - workflow
created: 2026-12-26
updated: 2026-12-27
status: evergreen
aliases:
  - template
---

# 📝 Notebook → Markdown Notes Template

> 🌍 **Universal template** — works for **any** subject ([[NumPy]], [[Pandas]], [[Matplotlib]], [[Seaborn]], [[Scikit-learn]], and future topics). One template, many notes files.
> 🎯 **What this is:** The reusable blueprint for turning a Jupyter notebook into beautiful, readable study notes.
> 🤖 **How to use it:** When the notebook grows, say **"create the md file of my code"**.
> The agent will read this template + the notebook + the existing notes file, then **merge** the new material in.
> 🧭 **Graph placement:** every notes file lives in `brain/docs/<subject>/<note-name>.md` and links up to its topic hub in `brain/docs/ml-basics/` and to [[Machine Learning Basics]].

---

## 1. 🗺️ Inputs & Outputs

| Type | Path | Notes |
| --- | --- | --- |
| 📥 Source | `machine-learning/notebooks/<subject>/<name>.ipynb` | The notebook being studied (e.g. `machine-learning/notebooks/numpy/basics.ipynb`) |
| 🧩 This template | `brain/docs/template.md` | Universal — never edited by a merge, only rules + shape |
| 📤 Output | `brain/docs/<subject>/<note-name>.md` | The notes file that gets **updated in place** |
| 🧭 Topic hub | `brain/docs/ml-basics/<Subject>.md` | Links this note into the Obsidian graph |
| 🧠 Parent MOC | `brain/docs/Machine Learning Basics.md` | Root of the knowledge graph |
| 📜 Sync log | `brain/docs/logs/notes-sync-log.xlsx` | Excel history of every note created/merged (date, time, files) — written by the automation script |
| 📚 Extra docs | `brain/docs/*.md` | Reference as `[label](file.md)` relative links |

> 🆕 **New subject later?** Make a new output file (e.g. `brain/docs/pandas/pandas-basics.md`) using this same template, and start a fresh sync ledger.
> 🧭 **Graph placement:** Every notes file links to its topic hub in `brain/docs/ml-basics/` (e.g. [[NumPy]], [[Pandas]], [[Matplotlib]], [[Seaborn]], [[Scikit-learn]]) and to [[Machine Learning Basics]], so it shows up under the right node in Obsidian's graph view. Add the new note to its hub's `📓 Notes` table too.

---

## 🔗 Connected Topic Hubs

This universal template powers the notes for **every** topic hub in the vault:

| 🧭 Hub | 📁 Subject folder | 📌 Status |
| --- | --- | --- |
| [[NumPy]] | `brain/docs/numpy/` | 🟢 active |
| [[Pandas]] | `brain/docs/pandas/` | ⚪ ready |
| [[Matplotlib]] | `brain/docs/matplotlib/` | ⚪ ready |
| [[Seaborn]] | `brain/docs/seaborn/` | ⚪ ready |
| [[Scikit-learn]] | `brain/docs/scikit-learn/` | ⚪ ready |

⬆️ **Parent:** [[Machine Learning Basics]]

---

## 2. 🧱 Document Shape

Every notes file generated from this template must contain these parts, in this order:

```markdown
---
title: <Subject> Basics
type: note
tags:
  - <subject>
  - python
  - machine-learning
created: YYYY-MM-DD
updated: YYYY-MM-DD
status: growing
---

# <emoji> <Subject> — Notes from the Official Docs

> 📓 **Source notebook:** link
> 🎯 **Goal:** one-line description
> 🗂️ **Generated with:** [[template]]
> 🧭 **Topic hub:** [[<Subject>]] · **Parent:** [[Machine Learning Basics]]

---

## 📑 Table of Contents
1. [emoji Section Title](#anchor)     ← keep in sync with sections

---

## <emoji> <Section Title>

**Covers:** `functions` / `concepts` in this section.

```python
<exact code from the notebook, grouped by concept>
```

**Output:** (only if the cell has real stored output)

```text
<exact expected output>
```

### 🧠 <Sub-explanation / Cheat Sheet / Rules>
- tables for comparisons, bullets for rules
- ⚠️ / 💡 / ✅ callouts for gotchas and golden rules

---

## 🔗 Connections
- 🧭 Topic hub: [[<Subject>]]
- 🧠 Parent: [[Machine Learning Basics]]
- 🧩 Template: [[template]]

---

## 🗂️ Sync Info
... (see §4)
```

---

## 3. 🎨 Style Rules

### ✍️ Structure

- **One `##` section per logical topic**, not necessarily one per notebook cell.
  - Merge consecutive code cells that belong to the same concept into one code block.
  - Split one big cell only if it covers clearly different topics.
- Section headings: `## <emoji> <Title>` — 2–4 emojis max per section, no emoji spam.
- Keep markdown headings inside sections rare; prefer `**bold**` labels and tables.

### 🖥️ Code blocks

- Language tag `python` for code, `text` for outputs.
- Copy code **verbatim** (including comments) so it matches the notebook.
- Keep the user's own comments — they explain their understanding.
- Trim `execution_count` noise; never include `Out[...]` raw reprs unless the notebook stores them as text.
- If a cell depends on an earlier variable (e.g. `a`), mention it in the surrounding text.

### 📊 Explanations

- Start each section with **Covers:** listing the functions/concepts.
- Use tables for API comparisons and attribute lists.
- Use callouts for important truths:
  - `💡` tip / gotcha
  - `⚠️` caution / common mistake
  - `✅` golden rule
  - `🚧` still to cover
- Bold key terms on first mention.
- Keep the learner's original wording where it's clear; fix typos silently.
- **Correctness pass:** if a comment is slightly wrong, keep the idea but state it accurately.

### 🏷️ Emoji palette (stay consistent)

| Use | Emoji |
| --- | --- |
| Document title / header | 📘 🧮 |
| TOC / navigation | 📑 |
| Setup | 📦 |
| Definitions / notes | 🧠 💡 |
| Warnings / gotchas | ⚠️ |
| Rules / checklists | ✅ |
| Sorting / combining | 🔀 |
| Still to cover | 🚧 |
| Sync / metadata | 🗂️ 🔁 |
| Graph connections | 🔗 🧭 |

---

## 4. 🔄 Merge Rules (how updates work)

When told **"create the md file of my code"**, run this procedure:

1. **📖 Read** the notebook (`machine-learning/notebooks/<subject>/<name>.ipynb`), the existing notes file (if any), and this template.
2. **🔎 Find new cells.** Each notebook cell has an `id`. Compare against the **sync ledger** at the bottom of the notes file (and the `📌 Notebook cells synced` line).
3. **🧩 Map new cells** to an existing `##` section if they extend a concept; otherwise create a new `##` section.
4. **🪄 Write** in the style of this template — code blocks verbatim, explanations, tables, callouts.
5. **🔗 Update** the Table of Contents, the synced-cells list, the date, and the ledger.
6. **🚫 Never:**
   - delete or rewrite existing sections unless the notebook itself removed/changed cells (then update to match),
   - duplicate content already present,
   - reorder existing sections (append new sections at the end, before `🔗 Connections`),
   - alter this template file during a merge.
7. **📝 Preserve** the learner's original comments and voice; enhance structure only.
8. **🧪 Verify** every stored output matches the notebook; for cells with no stored output, either omit the output block or clearly mark it `# expected (not stored in notebook)`.
9. **🧭 Keep the graph intact:** the notes file links to its topic hub + [[Machine Learning Basics]], and the hub links back to the note.
10. **📜 Log every sync (Excel):** the Notes Sync automation script appends rows to `brain/docs/logs/notes-sync-log.xlsx` automatically — automated agents must NOT edit the logs folder. For a manual merge, run:
    ```sh
    /Users/sumitbhaya/projects/.venv/bin/python scripts/log_to_excel.py "YYYY-MM-DD" "HH:MM" "🆕 Note created|🔄 Notes merged" "notebooks/<subject>/<name>.ipynb" "brain/docs/<subject>/<note>.md" "<cells>" "[[<note>]] linked from [[<Subject>]]" "✅ Success"
    ```
    Columns: Date | Time | Action | Notebook | Note file | Cells synced | Node updated | Status.

### 🧾 Sync ledger format (keep at bottom of every notes file)

```markdown
## 🗂️ Sync Info

- 📌 **Notebook cells synced:** `cell_id`, `cell_id`, ...
- 🔁 **Last updated:** YYYY-MM-DD
- 🔜 **Next update:** add new notebook cells, then ask: *"create the md file of my code"*

<!--
Sync ledger — used by brain/docs/template.md during merges, do not delete.
Last cell id: <id of the last notebook cell merged>
Sections: Section A | Section B | ...
-->
```

The HTML comment is invisible when rendered but gives the merge a reliable record of what's already been synced.

---

## 5. 🚀 Quick Prompt Cheat Sheet

| You say | Agent does |
| --- | --- |
| *"create the md file of my code"* | Reads notebook + this template + existing notes → merges new cells |
| *"create the md file from scratch"* | Regenerates `brain/docs/<subject>/<note-name>.md` from the notebook using this template |
| *"reformat / fix the notes"* | Applies §3 style rules to the whole notes file |
| *"new subject: <name>"* | Creates hub `brain/docs/ml-basics/<Name>.md` + notes `brain/docs/<name>/<name>-basics.md` from this template with a fresh ledger, linked from [[Machine Learning Basics]] |
