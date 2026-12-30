# AGENTS.md — Vault Workspace Guide

Personal machine-learning learning vault inside the Obsidian vault at `/Users/sumitbhaya/projects`.
It is a self-organizing notes system: **notebooks → AI-generated Obsidian notes → Excel logs → GitHub**, automated daily.

Git repo root: `/Users/sumitbhaya/projects` (GitHub: `sumit1ntech/ml-learning-vault-`, branch `main`, MIT license).

---

## 🗺️ Where everything lives

```text
/Users/sumitbhaya/projects/
├── AGENTS.md                     ← this file (workspace-wide agent rules)
├── README.md                     ← public animated README (GitHub)
├── .gitignore                    ← ignores .venv/, .obsidian/, .DS_Store, hidden automation state
├── .venv/                        ← shared Python env (Python 3.15.3) — never edit/commit
│
├── brain/
│   └── docs/                     ← 🧠 Obsidian study notes (graph notes)
│       ├── Machine Learning Basics.md   ← parent MOC / graph root
│       ├── template.md                  ← universal notebook → notes template
│       ├── ml-basics/                   ← topic hubs: NumPy.md, Pandas.md, Matplotlib.md, Seaborn.md, Scikit-learn.md
│       ├── numpy/NumPy Hub.md           ← ONE subject note per subject (all numpy notebooks merge here)
│       ├── pandas/ matplotlib/ seaborn/ scikit-learn/   ← placeholder folders for future notes
│       └── logs/
│           ├── notes-sync-log.xlsx      ← Excel log of every note created/merged (tracked)
│           ├── git-sync-log.xlsx        ← Excel log of every git commit/push (local only, gitignored)
│           ├── .notebook-hashes.txt     ← hidden state for notes automation (gitignored)
│           ├── .automation-output.log   ← raw notes-sync output (gitignored)
│           └── .git-automation-output.log ← raw git-sync output (gitignored)
│
├── machine-learning/             ← 📓 coding workspace
│   ├── notebooks/
│   │   ├── numpy/basics.ipynb   ← current notebook
│   │   ├── pandas/ matplotlib/ seaborn/ scikit-learn/   ← ready for future notebooks
│   │   └── (each has .gitkeep if empty)
│   ├── scripts/
│   │   ├── notes-sync.sh        ← hashes notebooks, detects changes, runs OpenCode agent
│   │   └── log_to_excel.py      ← writes rows to notes-sync-log.xlsx (stdlib only)
│   ├── requirements.txt         ← pinned snapshot of ../.venv
│   └── README.md
│
└── scripts/                      ← ⚙️ repo-level automation
    ├── git-autosync.sh          ← commit + push vault to GitHub
    └── log_git_to_excel.py      ← writes rows to git-sync-log.xlsx (stdlib only)
```

---

## 🔄 The workflow (how the system works)

### 1. 📓 Writing code
- Notebooks live at `machine-learning/notebooks/<subject>/<name>.ipynb` (numpy, pandas, matplotlib, seaborn, scikit-learn).
- Python env: shared `/Users/sumitbhaya/projects/.venv` (Python 3.15.3, numpy 2.5.5, ipykernel 7.4.0). Notebook kernel is `.venv (3.15.3)`. There is **no** `.venv` inside `machine-learning/`.
- `requirements.txt` is a pinned `name==version` snapshot of that venv; install with `pip install -r requirements.txt`.
- This is a learning scratchpad: no build, test, lint, or CI config.

### 2. 🧠 Notes generation (manual trigger)
When the user says **"create the md file of my code"** (or similar):
1. Read `brain/docs/template.md` first — it is the **universal template**. Follow it exactly.
2. Read the changed notebook(s) and the **single subject note** at `brain/docs/<subject>/<Subject> Hub.md` (e.g. all NumPy notebooks → `brain/docs/numpy/NumPy Hub.md`, Pandas → `brain/docs/pandas/Pandas Hub.md`).
3. **New subject note** → create from template: YAML frontmatter, header quote listing all source notebooks, TOC, sections with verbatim `python` code blocks + `text` outputs + tables/callouts, Connections, Sync Info with sync ledger.
4. **Existing subject note** → merge **only new cells** by comparing notebook cell IDs against the sync ledger / synced-cells line. New cells from another notebook of the same subject (e.g. `questions.ipynb`) also merge into this SAME note — **never create a separate note file per notebook**. Never duplicate or delete existing content. Update TOC, `Notebooks covered`, synced cells, Last updated date, ledger.
5. Keep the graph connected: the note links `[[<Subject>]]` and `[[Machine Learning Basics]]`; the hub `brain/docs/ml-basics/<Subject>.md` lists the subject note in its 📘 Notes table, and has a `## 📓 Notebooks` section linking **every notebook file directly** as `[[<name>.ipynb]]` (e.g. `[[basics.ipynb]]`, `[[questions.ipynb]]`). New subject → create hub + subject folder + add row to `Machine Learning Basics.md`.
6. **Log it:** run the logger for manual merges (automated agents must NOT edit logs):
   ```sh
   /Users/sumitbhaya/projects/.venv/bin/python machine-learning/scripts/log_to_excel.py \
     "YYYY-MM-DD" "HH:MM" "🆕 Note created|🔄 Notes merged" \
     "notebooks/<subject>/<name>.ipynb" "brain/docs/<subject>/<Subject> Hub.md" \
     "<cells>" "[[<Subject> Hub]] linked from [[<Subject>]]" "✅ Success"
   ```

### 3. ⏰ Automation 1 — Notes Sync (daily 21:00 IST)
- OpenCode automation: `Notes Sync — notebooks → brain/docs` (cron `0 21 * * *`, tz `Asia/Kolkata`).
- Runs `machine-learning/scripts/notes-sync.sh`:
  1. Hashes all `machine-learning/notebooks/**/*.ipynb` with `shasum -a 256` and compares with `brain/docs/logs/.notebook-hashes.txt`.
  2. **No changes → exits silently** (no AI tokens).
  3. **Changed** → launches `opencode run --agent general --auto` with the template instructions. The agent creates/merges notes and links the graph, but does **not** touch the logs folder.
  4. Script appends row(s) to `brain/docs/logs/notes-sync-log.xlsx` (success or failure), updates hash state only on success.

### 4. ⏰ Automation 2 — Git Auto-Sync (daily 21:30 IST)
- OpenCode automation: `Git Auto-Sync — commit + push vault` (cron `30 21 * * *`, tz `Asia/Kolkata`).
- Runs `scripts/git-autosync.sh`:
  1. Waits if `notes-sync.sh` is still running (up to ~50 min).
  2. `git add -A` (respects `.gitignore`); if changes → commit `🤖 Auto-sync: notes + logs <date> <time>`.
  3. Pushes pending commits to `origin main` (git auth via installed `gh` CLI).
  4. Appends a row to `brain/docs/logs/git-sync-log.xlsx`. If nothing changed and nothing to push → silent exit 0.

### 5. 📊 Excel logs
Both `.xlsx` logs are styled with headers, wrap, borders, zebra rows, and color-coded status cells. They are generated by Python stdlib (`zipfile` + XML) — **no openpyxl/xlsxwriter dependency**. The helpers rewrite `xl/styles.xml` and append a row to `sheet1.xml` before `</sheetData>`. Columns:
- **Notes log:** Date | Time | Action | Notebook | Note file | Cells synced | Node updated | Status
- **Git log:** Date | Time | Action | Branch | Commit | Files | Status

---

## 🚫 Rules for agents

- **Do NOT edit** `.venv/`, `.obsidian/`, or `.DS_Store`.
- **Do NOT edit `brain/docs/template.md` during a merge**, and never rewrite `docs` templates casually.
- **Do NOT modify `brain/docs/logs/` from an automated agent prompt** — the scripts write the logs.
- `brain/docs/logs/git-sync-log.xlsx` is **gitignored on purpose** (written after each push to keep the repo clean). `notes-sync-log.xlsx` is tracked.
- Hidden automation state (`.notebook-hashes.txt`, `*.log` output) is gitignored — never commit it, never delete it unless the user asks.
- Preserve the learner's original comments/voice in notes; fix typos silently; state facts accurately.
- **Graph rule:** one subject = one note node named `<Subject> Hub` (`brain/docs/<subject>/<Subject> Hub.md`, e.g. `NumPy Hub`, `Pandas Hub`). Never create a separate note node per notebook/ipynb (e.g. no `numpy-questions.md`). Link each `.ipynb` file **directly** from its subject hub's `📓 Notebooks` section (`[[questions.ipynb]]`).
- When adding a new note file (subject note or hub), link it from its hub/parent and keep the Obsidian graph connected.
- Commit/push only when asked or via the automation; the repo auto-pushes daily at 21:30 IST.
- The old `machine-learning/AGENTS.md` was moved to this root file so agents see the whole workspace (notes + code + automations).

---

## 🧰 Handy commands

```sh
# Run notes sync manually (quiet if no notebook changes)
/Users/sumitbhaya/projects/machine-learning/scripts/notes-sync.sh

# Run git auto-sync manually
/Users/sumitbhaya/projects/scripts/git-autosync.sh

# Check git state
cd /Users/sumitbhaya/projects && git status -sb && git log --oneline -5

# GitHub auth status
gh auth status
```
