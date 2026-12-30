---
title: NumPy Questions
type: note
tags:
  - numpy
  - python
  - machine-learning
created: 2026-12-30
updated: 2026-12-30
status: growing
---

# 🧮 NumPy Questions — Practice Notes

> 📓 **Source notebook:** [`notebooks/numpy/questions.ipynb`](../../notebooks/numpy/questions.ipynb)
> 🎯 **Goal:** Practice NumPy basics with small hands-on questions.
> 🗂️ **Generated with:** [[template]]
> 🧭 **Topic hub:** [[NumPy]] · **Parent:** [[Machine Learning Basics]]

---

## 📑 Table of Contents

1. [📦 Setup & Imports](#-setup--imports)
2. [🔀 Sorting an Array with `np.sort()`](#-sorting-an-array-with-npsort)

---

## 📦 Setup & Imports

Standard NumPy import used by every cell in this notebook.

```python
import numpy as np
```

---

## 🔀 Sorting an Array with `np.sort()`

**Covers:** `np.sort()` on a 1D integer array.

```python
arr = np.array([45, 12, 89, 3, 67, 21, 9, 100, 1])
sort_arr = np.sort(arr)
print(sort_arr)
```

### 🧠 Notes

- `np.sort(arr)` returns a **new sorted array** in ascending order — the original `arr` is left untouched.
- The result is assigned to `sort_arr`, so `sort_arr` holds `[  1   3   9  12  21  45  67  89 100]`.
- ⚠️ No output is stored in the notebook for this cell (run it to see the printed array).

---

## 🔗 Connections

- 🧭 Topic hub: [[NumPy]]
- 🧠 Parent: [[Machine Learning Basics]]
- 🧩 Template: [[template]]

---

## 🗂️ Sync Info

- 📌 **Notebook cells synced:** `703aba53`, `2b7442df`
- 🔁 **Last updated:** 2026-12-30
- 🔜 **Next update:** add new notebook cells, then ask: *"create the md file of my code"*

<!--
Sync ledger — used by brain/docs/template.md during merges, do not delete.
Last cell id: 2b7442df
Sections: Setup & Imports | Sorting an Array with np.sort()
-->
