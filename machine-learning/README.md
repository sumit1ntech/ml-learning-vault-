# 📓 machine-learning

Personal **NumPy / Pandas / Matplotlib / Seaborn / Scikit-learn** learning workspace inside the Obsidian vault at `/Users/sumitbhaya/projects`.

This folder holds the **code + automation for turning notebooks into study notes**. The notes themselves live in the vault at [`../brain/docs/`](../brain/docs/Machine%20Learning%20Basics.md).

---

## 📁 Inside this folder

```text
machine-learning/
├── notebooks/
│   ├── numpy/basics.ipynb      ← current notebook (NumPy official docs)
│   ├── pandas/                 ← ready for future notebooks
│   ├── matplotlib/
│   ├── seaborn/
│   └── scikit-learn/
├── scripts/
│   ├── notes-sync.sh           ← detects notebook changes, runs the OpenCode notes agent
│   └── log_to_excel.py         ← writes rows to brain/docs/logs/notes-sync-log.xlsx
├── requirements.txt            ← pinned snapshot of ../.venv (Python 3.15.3)
└── README.md
```

> 🧭 Workspace-wide agent rules live one level up at [`../AGENTS.md`](../AGENTS.md).

---

## 🚀 Environment

```bash
# shared venv lives at /Users/sumitbhaya/projects/.venv
/Users/sumitbhaya/projects/.venv/bin/python --version   # Python 3.15.3

# install pinned packages (if recreating the env)
pip install -r requirements.txt
```

Notebook kernel: **`.venv (3.15.3)`**.

---

## 🧠 How notes get generated

**Option A — automatic (daily 21:00 IST):**  
`scripts/notes-sync.sh` hashes every notebook, and only if something changed runs an OpenCode agent that follows [`../brain/docs/template.md`](../brain/docs/template.md) to create/merge notes in `../brain/docs/<subject>/`, link them into the Obsidian graph, and log the result in `../brain/docs/logs/notes-sync-log.xlsx`.

**Option B — instant:**  
Ask the agent: *"create the md file of my code"*.

**New notebook in an existing subject:** add `notebooks/<subject>/<name>.ipynb`; its notes merge into the subject's single `<Subject> Hub` note (`brain/docs/<subject>/<Subject> Hub.md` — e.g. `NumPy Hub.md`, `Pandas Hub.md`), and the `.ipynb` file gets linked directly from the `ml-basics/<Subject>.md` hub's `📓 Notebooks` section. No separate note node is created per notebook.

**New subject:** create `notebooks/<subject>/<name>.ipynb`; the notes automation creates the matching `brain/docs/<subject>/<Subject> Hub.md` note + `ml-basics/<Subject>.md` hub, and links the notebook directly in the hub.

**Git auto-sync (daily 21:30 IST):** `../scripts/git-autosync.sh` commits and pushes the whole vault to GitHub. Log: `../brain/docs/logs/git-sync-log.xlsx`.

---

## 📚 Notes & docs

- 🧠 Notes home: [`../brain/docs/Machine Learning Basics.md`](../brain/docs/Machine%20Learning%20Basics.md)
- 🧩 Notes template: [`../brain/docs/template.md`](../brain/docs/template.md)
- 📘 NumPy notes: [`../brain/docs/numpy/NumPy Hub.md`](../brain/docs/numpy/NumPy%20Hub.md)
- 🗺️ Workspace agent guide: [`../AGENTS.md`](../AGENTS.md)
