---
title: NumPy
type: topic
tags:
  - numpy
  - python
  - machine-learning
created: 2026-12-26
updated: 2027-01-01
status: growing
---

# 🧮 NumPy — Notes from the Official Docs

> 📓 **Source notebooks:** [`notebooks/numpy/basics.ipynb`](../../../machine-learning/notebooks/numpy/basics.ipynb) · [`notebooks/numpy/questions.ipynb`](../../../machine-learning/notebooks/numpy/questions.ipynb)
> 🎯 **Goal:** Learn NumPy step by step, straight from the official documentation.
> 🗂️ **Generated with:** [[template]] — re-run the template whenever the notebook grows.
> 🧠 **Parent:** [[Machine Learning Basics]]

---

## 📓 Notebooks

Every NumPy notebook connects directly to this node:

| Notebook | What's inside |
| --- | --- |
| [[basics.ipynb]] | NumPy basics from the official docs |
| [[questions.ipynb]] | Practice questions and answers |

---

## 📑 Table of Contents

1. [📦 Setup & Imports](#-setup--imports)
2. [🧱 Creating a 2D Array](#-creating-a-2d-array)
3. [🔍 Array Attributes](#-array-attributes)
4. [🏗️ How to Create a Basic Array](#-how-to-create-a-basic-array)
5. [🔀 Adding, Removing & Sorting Elements](#-adding-removing--sorting-elements)
6. [🧷 Joining Arrays with `np.concatenate()`](#-joining-arrays-with-npconcatenate)
7. [🧊 Multidimensional Arrays (3D) & `ndim`](#-multidimensional-arrays-3d--ndim)
8. [🔍 Array Methods & Type Casting](#-array-methods--type-casting)
9. [🐍 Python List vs NumPy Array](#-python-list-vs-numpy-array)
10. [📊 Aggregation Functions](#-aggregation-functions)
11. [🧪 Practice — Sorting an Array with `np.sort()`](#-practice--sorting-an-array-with-npsort)
12. [🧪 Practice — Array Properties & Data Types (Q1–Q2)](#-practice--array-properties--data-types-q1q2)

---

## 📦 Setup & Imports

Every NumPy script starts with the community-standard alias `np`.

```python
import numpy as np
import math
```

| Import | Why |
| --- | --- |
| `numpy as np` | The main library, always imported as `np` by convention |
| `math` | Standard library, used later to verify `np.prod`-style math with `math.prod()` |

---

## 🧱 Creating a 2D Array

Create a **2D array** with `np.array()` by passing a list of lists (rows inside an outer list).

```python
a = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])  # a 2D array
print(a, a.ndim, a.shape)
```

**Output:**

```text
[[ 1  2  3  4]
 [ 5  6  7  8]
 [ 9 10 11 12]] 2 (3, 4)
```

💡 **Gotcha:** NumPy can't put newlines between "array" and the next args, so `print(a, a.ndim, a.shape)` prints everything on a few lines.

---

## 🔍 Array Attributes

**Covers:** `ndim`, `shape`, `size`, and `dtype`.

```python
print(a.shape)  # to check the shape of the array
print(a.size)   # to check how many elements in the array
print(a.ndim)   # to check which dimension of the array is

b = math.prod([3, 4])  # checking the math function for me only
print(b)

# Remember these concepts (just to make sure something)
len(a.shape) == a.ndim
a.size == math.prod(a.shape)
```

**Output:**

```text
(3, 4)
12
2
12
True
```

> `True` is the result of the last expression, `a.size == math.prod(a.shape)` (stored as the cell's `execute_result`).

### 🧠 The Three Core Attributes

| Attribute | Meaning | Value for `a` |
| --- | --- | --- |
| `a.shape` | Tuple of the length of each dimension `(rows, cols)` | `(3, 4)` |
| `a.size` | Total number of elements | `12` |
| `a.ndim` | Number of dimensions (axes) | `2` |

### ✅ Golden Rules

- `len(a.shape) == a.ndim` → the length of `shape` **is** the number of dimensions.
- `a.size == math.prod(a.shape)` → the total number of elements is the product of all dimensions.

🧪 **`math.prod([3, 4])` → `12`** — multiplies all numbers in an iterable. Handy for verifying the rules above.

---

## 🏗️ How to Create a Basic Array

**Covers:** `np.zeros()`, `np.ones()`, `np.empty()`, `np.arange()`, `np.linspace()`, and the `dtype` keyword.

```python
# Creating an array filled with only zeros (0):
print(np.zeros(5))
# Or an array filled with 1's:
print(np.ones(5))
# Create an empty array with 2 elements
print(np.empty(1))  # output may vary — it generates random numbers inside the array

# Create an array with a range of elements:
# starts with 0 and works like Python's normal range function (start:stop:step)
print(np.arange(7))
print(np.arange(2, 9, 2))

# Create an array with custom elements & custom shape
print("Custom elements & custom shape")
print(np.full((3, 3), 9))

# You can also use np.linspace() to create an array with values
# that are spaced linearly in a specified interval: (num=5)
print(np.linspace(0, 20, num=5))

"""
Specifying your data type:
While the default data type is floating point (np.float64),
you can explicitly specify which data type you want using the "dtype" keyword.
"""

x = np.ones(7, dtype=np.int64)
print(x)

# Creating an identity matrix -> np.eye()
print(np.eye(3))  # with 3 rows and 3 columns
```

**Output:** *(expected — this cell has no stored output in the notebook)*

```text
[0. 0. 0. 0. 0.]
[1. 1. 1. 1. 1.]
[1.]
[0 1 2 3 4 5 6]
[2 4 6 8]
Custom elements & custom shape
[[9 9 9]
 [9 9 9]
 [9 9 9]]
[ 0.  5. 10. 15. 20.]
[1 1 1 1 1 1 1]
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
```

> ⚠️ The `[1.]` from `np.empty(1)` is **uninitialized memory** — that value is from this run and will vary on every execution (even though the notebook comment says "2 elements", the code passes `1`).

### 📋 Cheat Sheet

| Function | What it does | Example result |
| --- | --- | --- |
| `np.zeros(n)` | Array of `n` zeros (float64 by default) | `[0. 0. 0. 0. 0.]` |
| `np.ones(n)` | Array of `n` ones (float64 by default) | `[1. 1. 1. 1. 1.]` |
| `np.empty(n)` | **Uninitialized** array — contents are whatever was in memory (looks random) | arbitrary values |
| `np.arange(stop)` / `np.arange(start, stop, step)` | Like Python's `range()` but returns an ndarray | `np.arange(7)` → `[0 1 2 3 4 5 6]` |
| `np.linspace(start, stop, num=5)` | `num` values spaced **linearly** from `start` to `stop` (**inclusive**) | `[0. 5. 10. 15. 20.]` |
| `np.full(shape, fill_value)` | Array of the given `shape` filled with `fill_value` | `np.full((3, 3), 9)` → 3×3 array of `9`s |
| `np.eye(n)` | `n × n` **identity matrix** (1s on the diagonal, 0s elsewhere; floats by default) | `np.eye(3)` → 3×3 identity |

### ⚠️ Key Differences

- **`arange`** excludes `stop` (like `range`), and `step` controls the gap.
- **`linspace`** includes both `start` and `stop`, and `num` controls **how many** points.
- Default dtype is **floating point (`np.float64`)**, even when numbers look whole.
- Pass `dtype=np.int64` (etc.) to force a specific type — e.g. `np.ones(7, dtype=np.int64)` → `[1 1 1 1 1 1 1]`.

---

## 🔀 Adding, Removing & Sorting Elements

**Covers:** `np.sort()`, `np.concatenate()`.

```python
"""
Sorting an array is simple with "np.sort()".
You can specify the axis, kind, and order when you call the function.
"""

arr = np.array([[2, 1, 5, 3, 7, 4, 6, 8]])
print(arr)
# Return a sorted copy of an array.
print(np.sort(arr))  # Sorting the array with the help of "np.sort()"
```

**Output:**

```text
[[2 1 5 3 7 4 6 8]]
[[1 2 3 4 5 6 7 8]]
```

### 🧠 Notes

- `np.sort(arr)` returns a **new sorted array** — `arr` itself stays unchanged (so `print(arr)` still shows the unsorted values).
- Optional arguments: `axis`, `kind`, and `order` (useful later for structured arrays).
- `arr` here is a 2D array with one row, so sorting happens along the last axis by default.

### 🧰 More Sorting Functions

In addition to `sort`, which returns a **sorted copy** of an array, you can use:

**Output:** *(stored `execute_result` of the docstring cell)*

```text
In addition to sort, which returns a sorted copy of an array, you can use:

argsort, which is an indirect sort along a specified axis,
lexsort, which is an indirect stable sort on multiple keys,
searchsorted, which will find elements in a sorted array, and
partition, which is a partial sort.
To read more about sorting an array, see: sort.
```

| Function | What it does |
| --- | --- |
| `np.argsort()` | **Indirect sort** along a specified axis — returns the *indices* that would sort the array |
| `np.lexsort()` | **Indirect stable sort** on **multiple keys** |
| `np.searchsorted()` | Finds elements in a **sorted array** (where a value would be inserted to keep order) |
| `np.partition()` | **Partial sort** — puts the k-th element in its sorted position, smaller values before, larger after |

📖 **Read more:** [NumPy `sort` documentation](https://numpy.org/devdocs/reference/generated/numpy.sort.html#numpy.sort)

### 🚧 Still to cover

- Hands-on examples of `argsort`, `lexsort`, `searchsorted`, and `partition`.

---

## 🧷 Joining Arrays with `np.concatenate()`

**Covers:** `np.concatenate()` along `axis=0`.

```python
y = np.array([[1, 2], [3, 4]])
z = np.array([[5, 6]])

print(np.concatenate((y,z), axis=0))
```

**Output:**

```text
[[1 2]
 [3 4]
 [5 6]]
```

### 🧠 Notes

- `np.concatenate((a, b), axis=0)` joins arrays along the **first axis (rows)** — the arrays must match in every other dimension.
- Here `y` has shape `(2, 2)` and `z` has shape `(1, 2)`; both have 2 columns, so stacking on `axis=0` gives a `(3, 2)` result.
- Watch the tuple of arrays: `np.concatenate((y, z))` takes a **sequence** as its first argument, not two separate positional arguments.

💡 **Rule of thumb:** `axis=0` stacks vertically (adds rows) · `axis=1` stacks horizontally (adds columns).

---

## 🧊 Multidimensional Arrays (3D) & `ndim`

**Covers:** building a 3D array from nested lists and checking `.ndim`, `.size`, and `.shape`.

```python
array_example = np.array([[[1, 2, 3, 4], 
                           [5, 6, 7, 8]],
                          [[9, 1, 3, 6], 
                           [2, 7, 0, 5]],
                          [[1, 4, 9, 3], 
                           [8, 9, 7, 5]]])
print(array_example.ndim)
print(array_example.size)
print(array_example.shape)

# This is also a 3D array
arr3d = np.array([[[1,2], [3,4], [5,6], [7,8]]])
print(arr3d)
print(f"DIM = {arr3d.ndim}, Size = {arr3d.size}, Shape = {arr3d.shape}")
```

**Output:** *(expected — this cell has no stored output in the notebook)*

```text
3
24
(3, 2, 4)
[[[1 2]
  [3 4]
  [5 6]
  [7 8]]]
DIM = 3, Size = 8, Shape = (1, 4, 2)
```

### 🧠 Notes

- Three levels of nested lists → a **3D array**: `array_example.shape` is `(3, 2, 4)` (3 blocks × 2 rows × 4 columns).
- `array_example.ndim` → `3` — one dimension per nesting level, and `len(array_example.shape) == 3`.
- `array_example.size` → `24` (`3 × 2 × 4`), confirming `size == math.prod(shape)` for 3D arrays too.
- `array_example.shape` → `(3, 2, 4)`, matching the earlier rule `len(shape) == ndim`.
- Compare with `a`, the 2D array from earlier: two nesting levels (a list of rows) → `ndim == 2`.
- `arr3d` is still **3D** (`ndim = 3`) even though its first axis has length 1: `shape = (1, 4, 2)`, so `size = 1 × 4 × 2 = 8`.

💡 **Rule of thumb:** count the nested bracket levels to predict `ndim`; the shape tuple has one entry per level, from outermost to innermost.

---

## 🔍 Array Methods & Type Casting

**Covers:** `.dtype`, `.astype()`.

```python
# Checking any array type
arr1 = np.array([1, 2, 4, 5.6, 7.80, 9])
print(arr1.dtype)  # its float64 bcz the array have some floating values

# Changing array type | Type Conversion
arr1_typechange = arr1.astype(int)  # converting to INT64
print(arr1_typechange.dtype)
print(arr1_typechange)

# Calculate array memory usage
arr2 = np.array([1, 2, 4, 5.6, 7.80, 9], dtype=np.int32)
print(f"Array: {arr2}")
print(f"Data Type: {arr2.dtype}")
print(f"Total Storage: {arr2.nbytes}")
```

**Output:** *(expected — this cell has no stored output in the notebook)*

```text
float64
int64
[1 2 4 5 7 9]
Array: [1 2 4 5 7 9]
Data Type: int32
Total Storage: 24
```

### 🧠 Notes

- **`arr1.dtype`** → `float64` — NumPy promotes the whole array to a common type; one float in the list makes every element a float.
- **`arr1.astype(int)`** returns a **new array** cast to `int64` (the original `arr1` is unchanged).
- Casting a float to an integer **truncates** the fractional part (`5.6` → `5`, `7.80` → `7`), it does not round.
- **`dtype=np.int32`** converts values at creation time too — the floats are truncated to whole numbers (`5.6` → `5`, `7.80` → `7`) and stored as 32-bit integers.
- **`arr2.nbytes`** → `24` — total bytes used: `6` elements × `4` bytes per `int32` = `24` bytes.

⚠️ **Gotcha:** `np.array([1, 2, 4, 5.6, 7.80, 9])` stores all values as floats, so `print(arr1)` shows them as `1.`, `2.`, … after conversion only `astype(int)` makes them whole integers.

---

## 🐍 Python List vs NumPy Array

**Covers:** elementwise arithmetic (vectorization), scalar broadcasting, and `+ 5` / `* 2` behaviour.

```python
# Increasing +5 in Normal PyList:
pyList = [1, 3, 7, 9, 6, 4]
print(pyList * 2)  # it replicates the list

for i in range(len(pyList)):
    pyList[i] = pyList[i] + 5
print(pyList)

# Increasing +5 in NumPy Array:
np_array = np.array([1, 3, 7, 9, 6, 4])
print(np_array + 5)
print(np_array * 2)  # it multiplies 2 with each element (automatically)
```

### 🧠 Python List vs NumPy Array

| Operation | Python `list` | NumPy `ndarray` |
| --- | --- | --- |
| `x * 2` | **Repeats** the sequence: `[1, 3, 7, 9, 6, 4, 1, 3, 7, 9, 6, 4]` | **Elementwise multiply**: `[ 2  6 14 18 12  8]` |
| `x + 5` | ❌ `TypeError` (can only concatenate list) | **Broadcasts** the scalar to every element: `[ 6  8 12 14 11  9]` |
| `x + 5` effect | Needs an explicit `for` loop | One vectorized expression |

💡 **Why NumPy wins:** elementwise operations run in compiled C loops, so they are both shorter to write and much faster than Python loops — no `for` loop needed.

---

## 📊 Aggregation Functions

**Covers:** `np.sum()`, `np.mean()`, `np.median()`, `np.min()`, `np.max()`, `np.std()`, `np.var()`.

```python
array = np.array([10, 20, 30, 40, 50])
print(np.sum(array))
print(np.mean(array))
print(np.median(array))
print(np.min(array))
print(np.max(array))
print(np.std(array))
print(np.var(array))
```

**Output:**

```text
150
30.0
30.0
10
50
14.142135623730951
200.0
```

### 📋 Aggregation Cheat Sheet

| Function | Result for `[10, 20, 30, 40, 50]` | Meaning |
| --- | --- | --- |
| `np.sum()` | `150` | Total of all elements |
| `np.mean()` | `30.0` | Average (`sum / n`) |
| `np.median()` | `30.0` | Middle value when sorted |
| `np.min()` | `10` | Smallest element |
| `np.max()` | `50` | Largest element |
| `np.std()` | `14.142135623730951` | Standard deviation (√variance) |
| `np.var()` | `200.0` | Variance (average squared distance from the mean) |

💡 **Tip:** all of these accept an optional `axis=` argument to aggregate row-wise or column-wise on 2D+ arrays (e.g. `np.sum(a, axis=0)` sums each column).

---

## 🧪 Practice — Sorting an Array with `np.sort()`

**Source notebook:** [`questions.ipynb`](../../../machine-learning/notebooks/numpy/questions.ipynb)
**Covers:** `np.sort()` on a 1D integer array.

```python
import numpy as np

arr = np.array([45, 12, 89, 3, 67, 21, 9, 100, 1])
sort_arr = np.sort(arr)
print(sort_arr)
```

### 🧠 Notes

- `np.sort(arr)` returns a **new sorted array** in ascending order — the original `arr` is left untouched.
- The result is assigned to `sort_arr`, so `sort_arr` holds `[  1   3   9  12  21  45  67  89 100]`.
- ⚠️ No output is stored in the notebook for this cell (run it to see the printed array).

---

## 🧪 Practice — Array Properties & Data Types (Q1–Q2)

**Source notebook:** [`questions.ipynb`](../../../machine-learning/notebooks/numpy/questions.ipynb) · section **2. Array Properties & Data Types**
**Covers:** `.itemsize`, `.nbytes`, `dtype=np.int16`, `dtype=np.int32`.

### Q1. Find Array Element Size

Create an array with the `int16` data type and return the number of bytes used by each element.

```python
# Solution: .itemsize gives bytes used by each element
arr = np.array([1, 2, 3, 4, 5], dtype=np.int16)
print(arr)
print(arr.itemsize)  # int16 -> 2 bytes per element
```

**Output:**

```text
[1 2 3 4 5]
2
```

### Q2. Calculate Array Memory Usage

Create an array with the `int32` data type and calculate its total element storage in bytes using `nbytes`.

```python
# Solution: .nbytes gives total bytes = size x itemsize
arr = np.array([1, 2, 3, 4, 5], dtype=np.int32)
print(arr)
print(arr.nbytes)  # 5 elements x 4 bytes (int32) = 20 bytes
```

**Output:**

```text
[1 2 3 4 5]
20
```

### 🧠 `itemsize` vs `nbytes` Cheat Sheet

| Attribute | Meaning | Example |
| --- | --- | --- |
| `arr.itemsize` | Bytes used by **one element** | `int16` → `2` bytes |
| `arr.nbytes` | Total bytes for the whole array (`size × itemsize`) | 5 elements × `int32` (4 bytes) = `20` bytes |

✅ **Golden rule:** `arr.nbytes == arr.size * arr.itemsize`.

💡 **Tip:** `dtype=np.int16` allocates 2 bytes per element; `np.int32` allocates 4 bytes — a smaller dtype uses less memory.

---

## 🔗 Connections

- 🧠 Parent: [[Machine Learning Basics]]
- 🧩 Template: [[template]]
- 📓 Notebooks: [[basics.ipynb]] · [[questions.ipynb]]
- 📖 Official docs: <https://numpy.org/devdocs/user/absolute_beginners.html>
- 🚧 Coming next: array indexing & slicing, shape manipulation (`reshape`, `transpose`), broadcasting

---

## 🗂️ Sync Info

- 📓 **Notebooks covered:** `notebooks/numpy/basics.ipynb`, `notebooks/numpy/questions.ipynb`
- 📌 **Notebook cells synced:** `ab3dae1c`, `ddb5008c`, `49b03c86`, `4916e935`, `ba0f99be`, `22acad46`, `ca4da996`, `082f36f5`, `037fb170`, `dfde3e25`, `f00bbc22`, `94b98a19`, `b841d322`, `239c1442`, `e2a4066e`, `f62cb3fd`, `1f2f3242`, `703aba53`, `2b7442df`, `a1b2c3d4`, `8e7f6a5b`, `c9d0e1f2`, `3a4b5c6d`, `7e8f9a0b`, `1c2d3e4f`
- 🔁 **Last updated:** 2027-01-01
- 🔜 **Next update:** add new notebook cells, then ask: *"create the md file of my code"*

<!--
Sync ledger — used by brain/docs/template.md during merges, do not delete.
Last cell id: 1c2d3e4f
Notebooks: notebooks/numpy/basics.ipynb | notebooks/numpy/questions.ipynb
Sections: Setup & Imports | Creating a 2D Array | Array Attributes | How to Create a Basic Array | Adding, Removing & Sorting Elements | Joining Arrays with np.concatenate() | Multidimensional Arrays (3D) & ndim | Array Methods & Type Casting | Python List vs NumPy Array | Aggregation Functions | Practice — Sorting an Array with np.sort() | Practice — Array Properties & Data Types (Q1–Q2)
-->
