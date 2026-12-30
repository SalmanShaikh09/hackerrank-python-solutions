# 🔀 Python If-Else — HackerRank Python Solution

## 🔗 Problem Link

[View Problem on HackerRank](https://www.hackerrank.com/challenges/py-if-else/problem)

## 🔍 Understanding the Problem

In this problem, we are given an integer `n`.

Our task is to determine whether the number is **Weird** or **Not Weird** based on the given conditions.

The problem provides four rules:

1. If `n` is odd, print `Weird`.
2. If `n` is even and in the inclusive range of 2 to 5, print `Not Weird`.
3. If `n` is even and in the inclusive range of 6 to 20, print `Weird`.
4. If `n` is even and greater than 20, print `Not Weird`.

We need to check these conditions and print the appropriate result.

## 💡 My Approach: Conditional Statements (if, elif, else)

I solved this problem using Python's conditional statements.

Instead of using multiple independent `if` statements, I used an `if-elif-else` structure to check the conditions in order.

This approach helps execute the correct block of code based on the value of `n`.

### 1. Checking the Main Execution Block

```python
if __name__ == '__main__':
```

This condition checks whether the Python file is being executed directly.

If it is executed directly, the code inside this block runs.

### 2. Taking Input

```python
n = int(input().strip())
```

Here, we take an integer from the user.

Let's understand each function:

- `input()` reads the input as a string.
- `strip()` removes leading and trailing whitespace.
- `int()` converts the string into an integer.

For example:

```text
Input: 3
```

After conversion:

```python
n = 3
```

Now we can perform mathematical operations and comparisons on `n`.

### 3. Checking Whether the Number Is Odd

```python
if n % 2 != 0:
    print("Weird")
```

Here, I used the modulus operator `%`.

The modulus operator returns the remainder after division.

For example:

```python
7 % 2
```

Result:

```text
1
```

An odd number always gives a remainder of `1` when divided by `2`.

Therefore:

```python
n % 2 != 0
```

checks whether the number is odd.

If the condition is true, the program prints:

```text
Weird
```

### 4. Checking the Range from 2 to 5

```python
elif 2 <= n <= 5:
    print("Not Weird")
```

This condition checks whether `n` is between 2 and 5, including both endpoints.

Python allows us to write multiple comparisons together.

For example:

```python
2 <= n <= 5
```

This is equivalent to:

```python
2 <= n and n <= 5
```

If the number satisfies both comparisons, the condition becomes true.

For example:

```python
n = 4
```

Both conditions are true:

```text
2 <= 4  → True
4 <= 5  → True
```

Therefore, the output is:

```text
Not Weird
```

### 5. Checking the Range from 6 to 20

```python
elif 6 <= n <= 20:
    print("Weird")
```

This condition checks whether the number lies between 6 and 20, including both endpoints.

For example:

```python
n = 12
```

The condition becomes:

```text
6 <= 12 <= 20
```

Since the condition is true, the program prints:

```text
Weird
```

### 6. Using the Else Statement

```python
else:
    print("Not Weird")
```

The `else` block executes when none of the previous conditions are true.

Because the odd numbers have already been handled, the remaining numbers are even numbers greater than 20.

For example:

```python
n = 24
```

- The number is not odd.
- It is not between 2 and 5.
- It is not between 6 and 20.

Therefore, the `else` block executes and prints:

```text
Not Weird
```

## 🧪 Example

**Example 1**

Input:

```text
3
```

Output:

```text
Weird
```

Explanation:

3 is an odd number, so the first condition is true.

**Example 2**

Input:

```text
4
```

Output:

```text
Not Weird
```

Explanation:

4 is even and lies between 2 and 5.

**Example 3**

Input:

```text
18
```

Output:

```text
Weird
```

Explanation:

18 is even and lies between 6 and 20.

**Example 4**

Input:

```text
24
```

Output:

```text
Not Weird
```

Explanation:

24 is even and greater than 20.

## ⚙️ Complexity Analysis

The solution checks a fixed number of conditions.

- **Time Complexity:** O(1), because the number of comparisons does not depend on the input size.
- **Auxiliary Space Complexity:** O(1), because we use only a fixed number of variables.

## 📚 Python Concepts Covered

- Conditional Statements
- `if`, `elif`, and `else`
- Modulus Operator (`%`)
- Comparison Operators
- Chained Comparisons
- `input()` and `strip()`
- Type Conversion using `int()`
- Logical Thinking
- Main Execution Block (`if __name__ == '__main__'`)

## 🎯 What I Learned

This problem helped me strengthen my understanding of conditional statements and comparison operators in Python.

My biggest takeaway was learning how to use the `if-elif-else` structure to check multiple conditions in a logical order.

I also improved my understanding of the modulus operator and Python's chained comparisons.

**One more step forward in my Python problem-solving journey! 🚀**
