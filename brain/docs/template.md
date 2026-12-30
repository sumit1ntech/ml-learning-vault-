---
title: Notebook Notes Template
type: template
tags:
  - template
  - notes
  - workflow
created: 2026-12-26
updated: 2026-12-30
status: evergreen
aliases:
  - template
---

# 📝 Notebook → Markdown Notes Template

> 🌍 **Universal template** — works for **any** subject ([[NumPy]], [[Pandas]], [[Matplotlib]], [[Seaborn]], [[Scikit-learn]], and future topics). One template, **one node per subject**.
> 🎯 **What this is:** The reusable blueprint for turning Jupyter notebooks into beautiful, readable study notes.
> 🤖 **How to use it:** When the notebook grows, say **"create the md file of my code"**.
> The agent will read this template + the notebook + the existing topic node, then **merge** the new material in.
> 🧭 **Graph rule (important):** **One subject = ONE node total**, named `<Subject>` at `brain/docs/ml-basics/<Subject>.md` (e.g. `NumPy` for NumPy, `Pandas` for Pandas). That single node holds the overview, the `📓 Notebooks` direct links (`[[<name>.ipynb]]`), all study notes, and the sync ledger. **Never create a second hub/note node for a subject** (no `NumPy Hub`) and **never create a note node per notebook/ipynb** (no `numpy-questions.md`) — merge all notebooks of a subject into its single topic node.

---

## 1. 🗺️ Inputs & Outputs

| Type | Path | Notes |
| --- | --- | --- |
| 📥 Source | `machine-learning/notebooks/<subject>/<name>.ipynb` | The notebook(s) being studied (e.g. `basics.ipynb`, `questions.ipynb` for NumPy) |
| 🧩 This template | `brain/docs/template.md` | Universal — never edited by a merge, only rules + shape |
| 📤 Topic node | `brain/docs/ml-basics/<Subject>.md` | **ONE node per subject** (node name `<Subject>`); contains all study notes, notebook links, and sync ledger |
| 📓 Notebook links | `[[<name>.ipynb]]` in the node's `📓 Notebooks` section | Connects each notebook file **directly** to the topic node |
| 🧠 Parent MOC | `brain/docs/Machine Learning Basics.md` | Root of the knowledge graph |
| 📜 Sync log | `brain/docs/logs/notes-sync-log.xlsx` | Excel history of every note created/merged (date, time, files) — written by the automation script |
| 📚 Extra docs | `brain/docs/*.md` | Reference as `[label](file.md)` relative links |

> 🆕 **New subject later?** Create ONE node `brain/docs/ml-basics/<Subject>.md` from this template (fresh ledger), link every notebook directly in its `📓 Notebooks` section (`[[<name>.ipynb]]`), and add its row to [[Machine Learning Basics]].
> 🧭 **Graph shape:** `Machine Learning Basics` → `<Subject>` (single node, e.g. `NumPy`, `Pandas`) → each `[[<name>.ipynb]]` file. The node links back to [[Machine Learning Basics]]; every notebook links directly to the subject node.
> 🚫 **Do NOT** create a separate hub + notes pair (e.g. `NumPy` + `NumPy Hub`) or a note per notebook (e.g. `numpy-questions.md`) — exactly **ONE node per subject**!

---

## 🔗 Connected Topic Nodes

This universal template powers the single topic node for **every** subject in the vault:

| 🧭 Topic node | 📁 File | 📌 Status |
| --- | --- | --- |
| [[NumPy]] | `brain/docs/ml-basics/NumPy.md` | 🟢 active |
| [[Pandas]] | `brain/docs/ml-basics/Pandas.md` | ⚪ ready |
| [[Matplotlib]] | `brain/docs/ml-basics/Matplotlib.md` | ⚪ ready |
| [[Seaborn]] | `brain/docs/ml-basics/Seaborn.md` | ⚪ ready |
| [[Scikit-learn]] | `brain/docs/ml-basics/Scikit-learn.md` | ⚪ ready |

⬆️ **Parent:** [[Machine Learning Basics]]

---

## 2. 🧱 Document Shape

Every topic node generated from this template must contain these parts, in this order:

```markdown
---
title: <Subject>
type: topic
tags:
  - <subject>
  - python
  - machine-learning
created: YYYY-MM-DD
updated: YYYY-MM-DD
status: growing
---

# <emoji> <Subject> — Notes from the Official Docs

> 📓 **Source notebooks:** link(s) to every notebook merged into this topic node
> 🎯 **Goal:** one-line description
> 🗂️ **Generated with:** [[template]]
> 🧠 **Parent:** [[Machine Learning Basics]]

---

## 📓 Notebooks

| Notebook | What's inside |
| --- | --- |
| [[<name1>.ipynb]] | Short description |
| [[<name2>.ipynb]] | Short description |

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
- 🧠 Parent: [[Machine Learning Basics]]
- 🧩 Template: [[template]]
- 📓 Notebooks: [[<name1>.ipynb]] · [[<name2>.ipynb]]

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

1. **📖 Read** the notebook(s) (`machine-learning/notebooks/<subject>/<name>.ipynb`), the existing topic node (`brain/docs/ml-basics/<Subject>.md`, if any), and this template.
2. **🔎 Find new cells.** Each notebook cell has an `id`. Compare against the **sync ledger** at the bottom of the topic node (and the `📌 Notebook cells synced` line). Cell IDs are unique across notebooks.
3. **🧩 Map new cells** to an existing `##` section if they extend a concept; otherwise create a new `##` section. If the cells come from a **different notebook of the same subject**, add them as a section in the SAME topic node (never create a new node/file for that notebook or a second hub/note).
4. **🪄 Write** in the style of this template — code blocks verbatim, explanations, tables, callouts.
5. **🔗 Update** the Table of Contents, the `📓 Notebooks` table (add direct `[[<name>.ipynb]]` link if new notebook), the synced-cells list, `Notebooks covered`, the date, and the ledger.
6. **🚫 Never:**
   - **create a second node for a subject** (no `NumPy Hub` — only `NumPy`),
   - **create a separate note per notebook/ipynb** (no `numpy-questions.md`; only the single `NumPy` node),
   - delete or rewrite existing sections unless the notebook itself removed/changed cells (then update to match),
   - duplicate content already present,
   - reorder existing sections (append new sections at the end, before `🔗 Connections`),
   - alter this template file during a merge.
7. **📝 Preserve** the learner's original comments and voice; enhance structure only.
8. **🧪 Verify** every stored output matches the notebook; for cells with no stored output, either omit the output block or clearly mark it `# expected (not stored in notebook)`.
9. **🧭 Keep the graph intact:**
   - the single topic node links to [[Machine Learning Basics]] (and the parent MOC links back to the topic node),
   - the topic node has a `## 📓 Notebooks` section with a **direct wikilink to every notebook file** of that subject, e.g. `[[basics.ipynb]]`, `[[questions.ipynb]]` — add the new notebook link there too. Do **not** create a note node for it.
10. **📜 Log every sync (Excel):** the Notes Sync automation script appends rows to `brain/docs/logs/notes-sync-log.xlsx` automatically — automated agents must NOT edit the logs folder. For a manual merge, run:
    ```sh
    /Users/sumitbhaya/projects/.venv/bin/python scripts/log_to_excel.py "YYYY-MM-DD" "HH:MM" "🆕 Note created|🔄 Notes merged" "notebooks/<subject>/<name>.ipynb" "brain/docs/ml-basics/<Subject>.md" "<cells>" "[[<Subject>]] linked from [[Machine Learning Basics]]" "✅ Success"
    ```
    Columns: Date | Time | Action | Notebook | Note file | Cells synced | Node updated | Status.

### 🧾 Sync ledger format (keep at bottom of every topic node)

```markdown
## 🗂️ Sync Info

- 📓 **Notebooks covered:** `notebooks/<subject>/<name1>.ipynb`, `notebooks/<subject>/<name2>.ipynb`
- 📌 **Notebook cells synced:** `cell_id`, `cell_id`, ...
- 🔁 **Last updated:** YYYY-MM-DD
- 🔜 **Next update:** add new notebook cells, then ask: *"create the md file of my code"*

<!--
Sync ledger — used by brain/docs/template.md during merges, do not delete.
Last cell id: <id of the last notebook cell merged>
Notebooks: notebooks/<subject>/<name1>.ipynb | notebooks/<subject>/<name2>.ipynb
Sections: Section A | Section B | ...
-->
```

The HTML comment is invisible when rendered but gives the merge a reliable record of what's already been synced.

---

## 5. 🚀 Quick Prompt Cheat Sheet

| You say | Agent does |
| --- | --- |
| *"create the md file of my code"* | Reads notebook + this template + existing topic node → merges new cells into the same `<Subject>` node; links new notebook directly in `📓 Notebooks` |
| *"create the md file from scratch"* | Regenerates `brain/docs/ml-basics/<Subject>.md` from the notebook(s) using this template |
| *"reformat / fix the notes"* | Applies §3 style rules to the whole topic node |
| *"new subject: <name>"* | Creates ONE node `brain/docs/ml-basics/<Name>.md` from this template with a fresh ledger, links the `.ipynb` directly in it, and links the node from [[Machine Learning Basics]] |
