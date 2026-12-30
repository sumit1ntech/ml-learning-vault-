<div align="center">

<!-- ✨ Animated header -->
<a href="https://github.com/sumit1ntech/ml-learning-vault-">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=32&duration=3000&pause=900&color=4F8CC9&center=true&vCenter=true&width=760&lines=ML+Learning+Vault+%F0%9F%A7%A0;Notebooks+%E2%86%92+Obsidian+Notes;Auto+Synced+%26+Auto+Pushed+%F0%9F%9A%80" alt="Typing SVG" />
</a>

<br/>

<!-- 🏷️ Badges -->
![Python](https://img.shields.io/badge/Python-3.15-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-2.5-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Obsidian](https://img.shields.io/badge/Obsidian-Vault-7C3AED?style=for-the-badge&logo=obsidian&logoColor=white)
![License](https://img.shields.io/github/license/sumit1ntech/ml-learning-vault-?style=for-the-badge&logo=opensourceinitiative&logoColor=white&color=22c55e)
![Last Commit](https://img.shields.io/github/last-commit/sumit1ntech/ml-learning-vault-?style=for-the-badge&logo=github&color=1F4E78)

<br/>

> 📚 **My personal machine-learning second brain** — raw Jupyter notebooks are automatically turned into beautiful, linked Obsidian notes, logged in Excel, committed and pushed to GitHub every night. 🤖

</div>

---

## ✨ What is this vault?

This repo is a self-organizing learning system:

- 📓 **I code** in Jupyter notebooks inside `machine-learning/notebooks/<subject>/`
- 🧠 **An OpenCode agent** reads the notebooks, follows a universal template, and writes structured study notes into `brain/docs/`
- 🕸️ Notes are linked with `[[wikilinks]]` so they form a mind map in **Obsidian's graph view**
- 📊 Every change is tracked in styled **Excel logs**
- ☁️ Everything is automatically committed and pushed to GitHub every night

No manual copy-paste. Write code → wake up to notes on GitHub. 🚀

---

## 🏗️ How the automation works

```mermaid
flowchart LR
    A["📓 Jupyter Notebooks<br/>machine-learning/notebooks/"] --> B{"🔐 Hash changed?"}
    B -- "No 😴" --> Z["Quiet exit<br/>0 tokens"]
    B -- "Yes 🔔" --> C["🤖 OpenCode Agent<br/>follows template.md"]
    C --> D["🧠 Obsidian Notes<br/>brain/docs/"]
    D --> E["📊 notes-sync-log.xlsx"]
    D --> F["⏰ Git Auto-Sync<br/>21:30 IST"]
    F --> G["☁️ GitHub<br/>main branch"]
    G --> H["📊 git-sync-log.xlsx"]
```

| ⏰ Time (IST) | 🤖 Automation | ⚙️ Script | 📜 Log |
| --- | --- | --- | --- |
| **21:00 daily** | `Notes Sync — notebooks → brain/docs` | `machine-learning/scripts/notes-sync.sh` | `brain/docs/logs/notes-sync-log.xlsx` |
| **21:30 daily** | `Git Auto-Sync — commit + push vault` | `scripts/git-autosync.sh` | `brain/docs/logs/git-sync-log.xlsx` |

> 💡 **Notes Sync** hashes every notebook and wakes the AI **only when something changed**.  
> 💡 **Git Auto-Sync** waits for Notes Sync if it's still running, then commits with `🤖 Auto-sync: notes + logs <date> <time>` and pushes.

---

## 📁 Vault structure

```text
ml-learning-vault-/
│
├── 🧠 brain/
│   └── docs/
│       ├── Machine Learning Basics.md   ← 🗺️ parent MOC / graph root
│       ├── template.md                  ← 🧩 universal notebook → notes template
│       ├── ml-basics/                   ← ONE topic node per subject (NumPy.md, Pandas.md, Matplotlib.md, ...)
│       ├── pandas/ matplotlib/ seaborn/ scikit-learn/   ← placeholder folders
│       └── logs/
│           ├── notes-sync-log.xlsx      ← 📊 notes automation history
│           └── git-sync-log.xlsx        ← 📊 git automation history
│
├── 📓 machine-learning/
│   ├── notebooks/
│   │   ├── numpy/basics.ipynb
│   │   ├── pandas/
│   │   ├── matplotlib/
│   │   ├── seaborn/
│   │   └── scikit-learn/
│   ├── scripts/
│   │   ├── notes-sync.sh                ← change detector + agent runner
│   │   └── log_to_excel.py              ← Excel log writer (stdlib only)
│   ├── requirements.txt                 ← pinned Python packages
│   ├── README.md
│   └── AGENTS.md
│
├── ⚙️ scripts/
│   ├── git-autosync.sh                  ← commit + push automation
│   └── log_git_to_excel.py              ← git Excel log writer
│
├── .gitignore
└── LICENSE
```

---

## 🕸️ Obsidian graph

```text
🧠 Machine Learning Basics
├── 🧮 NumPy                 ← ONE node per topic (all notes live here)
│   ├── 📓 basics.ipynb      ← every notebook file links directly to its topic node
│   └── 📓 questions.ipynb
├── 🐼 Pandas
├── 📊 Matplotlib
├── 🎨 Seaborn
└── 🤖 Scikit-learn
```

> 🧭 **Graph rule:** one subject → **ONE topic node total**, named `<Subject>` (`brain/docs/ml-basics/<Subject>.md` — e.g. `NumPy`, `Pandas`). That single node holds all study notes + direct notebook links (`[[questions.ipynb]]` → `NumPy`). No `NumPy Hub` / second node, no note node per notebook.

Every topic node links **up** to the parent MOC, and each `.ipynb` notebook links directly to its topic node, so the graph grows itself as each topic is added. Start reading at [`brain/docs/Machine Learning Basics.md`](brain/docs/Machine%20Learning%20Basics.md).

---

## 🚀 Getting started

```bash
# 1. Clone
git clone https://github.com/sumit1ntech/ml-learning-vault-.git
cd ml-learning-vault-

# 2. Create the Python environment
python -m venv .venv
source .venv/bin/activate

# 3. Install pinned packages
pip install -r machine-learning/requirements.txt

# 4. Open the vault in Obsidian and pick a kernel for the notebook
#    Kernel: .venv  (machine-learning/notebooks/numpy/basics.ipynb)
```

---

## 📝 Adding new notes

**Option A — automatic 🤖**  
Create or edit any notebook under `machine-learning/notebooks/<subject>/`. At 21:00 IST the Notes Sync agent detects the change, merges the notes into the subject's single topic node (`brain/docs/ml-basics/<Subject>.md` — e.g. `NumPy.md`, `Pandas.md`), links the `.ipynb` file directly in its `📓 Notebooks` section, and logs it in Excel. At 21:30 IST Git Auto-Sync commits and pushes everything.

**Option B — instant ⚡**  
Ask your OpenCode agent: *"create the md file of my code"*. It follows [`brain/docs/template.md`](brain/docs/template.md), merges only the new cells (using the sync ledger), and updates the graph + logs.

**Adding a brand-new subject 🆕**
1. Create `machine-learning/notebooks/<subject>/` and add a notebook.
2. The agent auto-creates ONE topic node `brain/docs/ml-basics/<Subject>.md` (e.g. `Pandas.md`), links the `.ipynb` directly in its `📓 Notebooks` section, and links the node from the parent MOC.

---

## 🛠️ Tech & tools

<div align="center">

![OpenCode](https://img.shields.io/badge/OpenCode-Automation-111827?style=flat-square)
![Git](https://img.shields.io/badge/Git-Auto--Sync-F05032?style=flat-square&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Published-181717?style=flat-square&logo=github&logoColor=white)
![Markdown](https://img.shields.io/badge/Markdown-Notes-000000?style=flat-square&logo=markdown&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-Logs-217346?style=flat-square&logo=microsoftexcel&logoColor=white)

</div>

---

## 📄 License

MIT © [𝙎𝙪𝙢𝙞𝙩 𝘽𝙝𝙖𝙮𝙖](https://github.com/sumit1ntech) — see [`LICENSE`](LICENSE).

<div align="center">

<!-- 🌊 Animated footer -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:4F8CC9,100:1F4E78&height=120&section=footer" width="100%" alt="footer" />

⭐ **Learning in public — one notebook at a time.**

</div>
