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
> Everything below links back here, and each topic is ONE node holding its notes + direct notebook links.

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
├── ml-basics/                      ← ONE topic node per subject (notes + notebook links live here)
│   ├── 🧮 NumPy.md
│   ├── 🐼 Pandas.md
│   ├── 📊 Matplotlib.md
│   ├── 🎨 Seaborn.md
│   └── 🤖 Scikit-learn.md
├── pandas/ matplotlib/ seaborn/ scikit-learn/   ← placeholder folders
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

- Add ONE new `[[Topic]]` node in `brain/docs/ml-basics/` when starting a new library (e.g. a future `Deep Learning` node is a single file `ml-basics/Deep Learning.md`).
- Each topic is ONE node (e.g. [[NumPy]], [[Pandas]]) holding all notes + direct `[[<name>.ipynb]]` notebook links — never a separate hub/notes pair or per-notebook node.
