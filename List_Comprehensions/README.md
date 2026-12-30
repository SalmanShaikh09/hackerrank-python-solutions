# 📋 List Comprehensions — HackerRank Python Solution

A Python solution to the **List Comprehensions** problem on HackerRank.

This problem helped me understand nested list comprehensions, loops, conditional filtering, and how to generate combinations using a single expression.

**Problem Link:** [List Comprehensions – HackerRank](https://www.hackerrank.com/challenges/list-comprehensions/problem)

---

## 🧠 Understanding the Problem

We are given four integers: `x`, `y`, `z`, and `n`.

Our task is to generate a list of all possible coordinates `[i, j, k]` where:

- `i` ranges from `0` to `x`.
- `j` ranges from `0` to `y`.
- `k` ranges from `0` to `z`.
- The sum of `i + j + k` must not be equal to `n`.

The final result should be a list containing all valid coordinate combinations.

**Example Input:**

```text
1
1
1
2
```

**Output:**

```python
[[0, 0, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 1, 1]]
```

---

## 💡 My Approach

I used a nested list comprehension to generate all possible coordinate combinations.

```python
result = [
    [i, j, k]
    for i in range(x + 1)
    for j in range(y + 1)
    for k in range(z + 1)
    if i + j + k != n
]
```

**Logic:**

1. The first `for` loop generates values of `i`.
2. The second `for` loop generates values of `j` for each value of `i`.
3. The third `for` loop generates values of `k` for every combination of `i` and `j`.
4. The `if` condition excludes combinations whose sum equals `n`.
5. The remaining valid combinations are stored as lists inside `result`.

---

## 🔍 Code Explanation

### 1. Taking input

```python
x = int(input())
y = int(input())
z = int(input())
n = int(input())
```

We take four integer inputs.

- `x`, `y`, and `z` define the maximum values for the three coordinates.
- `n` is the sum that must be excluded.

### 2. Understanding range()

```python
range(x + 1)
range(y + 1)
range(z + 1)
```

The `range()` function generates numbers starting from `0` up to, but not including, the given stopping value.

We use `+1` because the maximum values `x`, `y`, and `z` must also be included.

For example:

```python
x = 2

range(x + 1)
```

Generated values:

```text
0, 1, 2
```

### 3. Nested list comprehension

```python
[
    [i, j, k]
    for i in range(x + 1)
    for j in range(y + 1)
    for k in range(z + 1)
]
```

This generates every possible combination of the three coordinates.

The loop order is important:

- First, `i` is selected.
- Then all possible values of `j` are selected.
- For each `j`, all possible values of `k` are selected.

This is similar to writing three nested `for` loops.

### 4. Applying the condition

```python
if i + j + k != n
```

This condition filters out combinations where the sum of all three coordinates equals `n`.

Only combinations satisfying the condition are included in the final list.

### 5. Printing the result

```python
print(result)
```

Finally, we print the list containing all valid coordinate combinations.

---

## ⏱️ Time and Space Complexity

Let:

- `x + 1` be the number of possible values for `i`.
- `y + 1` be the number of possible values for `j`.
- `z + 1` be the number of possible values for `k`.

| Complexity | Explanation |
|---|---|
| **Time Complexity** | O((x + 1)(y + 1)(z + 1)) |
| **Space Complexity** | O((x + 1)(y + 1)(z + 1)) |

- **Time:** Every possible combination is checked once.
- **Space:** The result list stores all valid coordinate combinations.

---

## 🛠️ Concepts Covered

- `range()` function
- Nested loops
- List comprehension
- Nested list comprehension
- Conditional filtering
- Multiple loop ordering
- List creation

---

## 📚 What I Learned

By solving this problem, I improved my understanding of nested list comprehensions and how multiple loops can be combined into a single expression.

I also learned how the order of loops affects the generated combinations and how an `if` condition can filter unwanted results directly inside a list comprehension.

---

⭐ **Practising consistently and understanding the logic behind every line of code!**
