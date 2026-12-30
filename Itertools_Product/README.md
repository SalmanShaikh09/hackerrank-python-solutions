# 🔢 itertools.product() — HackerRank Python Solution

A Python solution to the **itertools.product()** problem on HackerRank.

This problem helped me understand Cartesian products, nested loops, tuples, and how to use the `product()` function from Python's `itertools` module.

**Problem Link:** [itertools.product() – HackerRank](https://www.hackerrank.com/challenges/itertools-product/problem)

---

## 🧠 Understanding the Problem

We are given two lists, `A` and `B`.

Our task is to find the Cartesian product of these two lists.

A Cartesian product means creating every possible pair by combining each element of the first list with every element of the second list.

For example:

**Input:**

```text
1 2
3 4
```

**Output:**

```text
(1, 3) (1, 4) (2, 3) (2, 4)
```

---

## 💡 My Approach

I explored two approaches to solve this problem.

### Approach 1: Using Nested Loops

```python
for X in A:
    for Y in B:
        cartesian = (X, Y)
        print(cartesian, end=" ")
```

**Logic:**

- The outer loop selects one element from list `A`.
- The inner loop goes through every element of list `B`.
- Each combination is stored as a tuple.
- The tuple is printed.

This approach manually generates every possible pair.

### Approach 2: Using itertools.product()

```python
from itertools import product

print(*product(A, B))
```

**Logic:**

- Import `product()` from the `itertools` module.
- `product(A, B)` generates all possible pairs between the two iterables.
- Each pair is returned as a tuple.
- The `*` operator unpacks the generated tuples so they can be printed separately.

This approach is shorter and avoids writing nested loops manually.

---

## 🔍 Important Concepts Explained

### 1. Cartesian Product

The Cartesian product combines every element of one iterable with every element of another iterable.

For example:

```python
A = [1, 2]
B = [3, 4]
```

The possible combinations are:

```python
(1, 3)
(1, 4)
(2, 3)
(2, 4)
```

### 2. itertools.product()

The `product()` function generates the Cartesian product of the given iterables.

**Syntax:**

```python
product(iterable1, iterable2)
```

Example:

```python
from itertools import product

A = [1, 2]
B = [3, 4]

result = product(A, B)

print(*result)
```

Output:

```text
(1, 3) (1, 4) (2, 3) (2, 4)
```

### 3. The Unpacking Operator (*)

The `*` operator unpacks the elements of an iterable.

For example:

```python
numbers = [10, 20, 30]

print(*numbers)
```

Output:

```text
10 20 30
```

In this problem:

```python
print(*product(A, B))
```

The `*` operator unpacks the generated tuples and passes them as separate arguments to `print()`.

---

## ⏱️ Time and Space Complexity

Let:

- `m` = number of elements in list `A`
- `n` = number of elements in list `B`

| Complexity | Explanation |
|---|---|
| **Time Complexity** | O(m × n) |
| **Space Complexity** | O(1) auxiliary space for the lazy product iterator, excluding output |

- **Time:** Every element of `A` is paired with every element of `B`.
- **Space:** `product()` returns an iterator that generates tuples as needed rather than storing the entire Cartesian product at once.

---

## 🛠️ Concepts Covered

- `itertools` module
- `product()` function
- Cartesian Product
- Nested loops
- Tuples
- List input using `map()`
- Unpacking operator (`*`)
- Iterators

---

## 📚 What I Learned

By solving this problem, I understood how Cartesian products work and how nested loops can generate every possible combination between two lists.

I also learned how the `itertools.product()` function provides a shorter and cleaner way to achieve the same result.

Comparing both approaches helped me understand the practical use of Python's built-in modules and how they can simplify code.

---

⭐ **Practising consistently and understanding the logic behind every line of code!**
