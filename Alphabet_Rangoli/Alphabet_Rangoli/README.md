# 🔤 Alphabet Rangoli — HackerRank Python Solution

A Python solution to the **Alphabet Rangoli** problem on HackerRank.

This problem helped me practise string manipulation, list comprehension, slicing, loops, and formatting output using built-in Python methods.

**Problem Link:** [Alphabet Rangoli – HackerRank](https://www.hackerrank.com/challenges/alphabet-rangoli/problem)

---

## 🧠 Understanding the Problem

We are given an integer `size`, and we need to print an alphabet rangoli pattern.

The pattern:

- Uses lowercase English letters.
- Starts with the letter corresponding to the given size.
- Arranges letters in decreasing order toward the middle.
- Mirrors the letters on the other side.
- Uses hyphens (`-`) between letters.
- Keeps every row centered with the same width.

For example, when `size = 3`, the output is:

```text
----c----
--c-b-c--
c-b-a-b-c
--c-b-c--
----c----
```

---

## 💡 My Approach

I used a `for` loop to generate each row of the rangoli.

For every row, I:

1. Used the `alpha` string to access alphabet characters.
2. Used `abs()` to calculate the required alphabet positions.
3. Used list comprehension to create the left side of the row.
4. Used slicing to create the mirrored right side.
5. Used `join()` to place hyphens between characters.
6. Used `center()` to align the row with the required width.

---

## 🔍 Code Explanation

### 1. Defining the alphabet and width

```python
alpha = "abcdefghijklmnopqrstuvwxyz"
width = 4 * size - 3
```

- `alpha` stores all lowercase English letters.
- `width` calculates the total width required for every row.

For example, if `size = 3`:

```python
width = 4 * 3 - 3
width = 9
```

Every row will have a width of 9 characters.

### 2. Generating the rows

```python
for i in range(size - 1, -size, -1):
```

This loop generates the upper, middle, and lower portions of the pattern.

For `size = 3`, the values of `i` are:

```text
2, 1, 0, -1, -2
```

There are `2 * size - 1` rows in total.

### 3. Creating the left side using list comprehension

```python
row_letters = [
    alpha[abs(j)]
    for j in range(size - 1, abs(i) - 1, -1)
]
```

This list comprehension selects the required alphabet characters for the current row.

- `range()` generates the alphabet indexes in decreasing order.
- `abs(i)` helps create the same pattern above and below the middle row.
- `alpha[abs(j)]` accesses the corresponding character from the alphabet.

For example, when `size = 3` and `i = 1`:

```python
range(2, 0, -1)
```

The generated values are:

```text
2, 1
```

Therefore:

```python
row_letters = ['c', 'b']
```

### 4. Creating the complete row

```python
row = "-".join(row_letters + row_letters[-2::-1])
```

This line combines the left side and its mirror image.

- `row_letters` contains the left side.
- `row_letters[-2::-1]` reverses the list while excluding its last element.
- `+` combines both lists.
- `join()` places a hyphen between every character.

For example:

```python
row_letters = ['c', 'b', 'a']
```

The reversed portion is:

```python
row_letters[-2::-1]
# ['b', 'c']
```

After combining:

```python
['c', 'b', 'a'] + ['b', 'c']
```

The final row becomes:

```text
c-b-a-b-c
```

### 5. Centering the row

```python
print(row.center(width, "-"))
```

The `center()` method places the row in the middle of the required width.

Any remaining space is filled with hyphens (`-`).

For example:

```python
row = "c-b-c"
width = 9

print(row.center(width, "-"))
```

Output:

```text
--c-b-c--
```

---

## ⏱️ Time and Space Complexity

Let `n` be the input size.

| Complexity | Explanation |
|---|---|
| **Time Complexity** | O(n²) |
| **Space Complexity** | O(n) auxiliary space |

- **Time:** There are `2n - 1` rows, and each row requires work proportional to its length. The total work is O(n²).
- **Space:** The temporary lists and row string require at most O(n) space.

---

## 🛠️ Concepts Covered

- `for` loops and `range()`
- `abs()` function
- List comprehension
- List concatenation
- List slicing and reversing
- String `join()` method
- String `center()` method
- Pattern printing

---

## 📚 What I Learned

By solving this problem, I improved my understanding of how list comprehension and slicing can be combined to generate patterns.

I also learned how to mirror a list without repeating its middle element and how to use the `center()` method to maintain consistent output alignment.

---

⭐ **Practising consistently and understanding the logic behind every line of code!**
