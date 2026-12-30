---
title: Machine Learning Basics
type: moc
tags:
  - moc
  - machine-learning
created: 2026-12-26
updated: 2026-12-26
status: growing
---

# 🧠 Machine Learning Basics

> 🗺️ **Map of Content (MOC)** — the parent node for all my machine learning learning notes.
> Everything below links back here, and each topic note links to its own notes.

## 📚 Topics

| Topic | Node | Status |
| --- | --- | --- |
| 🧮 NumPy | [[NumPy]] | 🟢 learning |
| 🐼 Pandas | [[Pandas]] | ⚪ planned |
| 📊 Matplotlib | [[Matplotlib]] | ⚪ planned |
| 🎨 Seaborn | [[Seaborn]] | ⚪ planned |
| 🤖 Scikit-learn | [[Scikit-learn]] | ⚪ planned |

## 🗂️ How this map is organized

```text
brain/docs/
├── 🧠 Machine Learning Basics.md   ← this MOC
├── 🧩 template.md                  ← universal notes template
├── ml-basics/                      ← topic hubs
│   ├── 🧮 NumPy.md
│   ├── 🐼 Pandas.md
│   ├── 📊 Matplotlib.md
│   ├── 🎨 Seaborn.md
│   └── 🤖 Scikit-learn.md
├── numpy/
│   └── 📘 NumPy Hub.md
├── pandas/                         ← notes coming soon
├── matplotlib/                     ← notes coming soon
├── seaborn/                        ← notes coming soon
├── scikit-learn/                   ← notes coming soon
└── logs/
    ├── 📊 notes-sync-log.xlsx      ← Excel notes automation history
    ├── 📊 git-sync-log.xlsx        ← Excel git auto-commit/push history
    ├── .notebook-hashes.txt        ← hidden hash state
    ├── .automation-output.log      ← hidden raw run output (notes sync)
    └── .git-automation-output.log  ← hidden raw run output (git push)
```

## 🔗 Connections

- 🧩 Universal notes template: [[template]]
- 📊 Auto-sync history (Excel): `brain/docs/logs/notes-sync-log.xlsx`
- 📊 Git push history (Excel): `brain/docs/logs/git-sync-log.xlsx`

## 📝 Notes

- Add a new `[[Topic]]` node in `brain/docs/ml-basics/` when starting a new library.
- Link each new topic note from its topic hub (e.g. NumPy notes → [[NumPy Hub]], notebooks → [[NumPy]]).
