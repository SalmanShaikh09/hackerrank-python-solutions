# 🎮 The Minion Game — HackerRank Python Solution

A Python solution to **The Minion Game** problem on HackerRank.

This problem helped me understand string traversal, vowel and consonant checking, substring counting, and how to solve a string problem efficiently without generating every possible substring.

**Problem Link:** [The Minion Game – HackerRank](https://www.hackerrank.com/challenges/the-minion-game/problem)

---

## 🧠 Understanding the Problem

We are given a string containing uppercase English letters.

Two players, Kevin and Stuart, play a game:

- **Kevin** makes words starting with vowels (`A, E, I, O, U`).
- **Stuart** makes words starting with consonants.
- Both players can create substrings starting from any position in the given string.
- Each occurrence of a substring gives one point to the player who created it.

The player with the highest score wins.

If both players have the same score, the result is a draw.

**Example Input:**

```text
BANANA
```

**Output:**

```text
Stuart 12
```

---

## 💡 My Approach

I used a `for` loop to traverse the string and calculate the scores of both players.

Instead of generating every possible substring, I used the remaining length of the string to calculate how many substrings can start at each position.

My logic:

1. Initialize both players' scores to zero.
2. Traverse the string using a `for` loop.
3. Check whether the current character is a vowel.
4. If it is a vowel, add the remaining substring count to Kevin's score.
5. Otherwise, add the remaining substring count to Stuart's score.
6. Compare both scores and print the winner.

---

## 🔍 Code Explanation

### 1. Initializing the scores

```python
kevin_score = 0
stuart_score = 0
```

Both players start with zero points.

We use these variables to keep track of their scores throughout the loop.

### 2. Traversing the string

```python
for i in range(len(string)):
```

The `range()` function generates indexes from `0` to `len(string) - 1`.

For example:

```python
string = "BANANA"
```

The indexes are:

```text
0, 1, 2, 3, 4, 5
```

Each iteration checks the character at the current index.

### 3. Checking for vowels

```python
if string[i] in "AEIOU":
```

This condition checks whether the current character is a vowel.

- If the character is a vowel, Kevin gets the points.
- Otherwise, Stuart gets the points.

### 4. Calculating possible substrings

```python
possible_substr = len(string) - i
kevin_score += possible_substr
```

This is the most important part of my solution.

The expression:

```python
len(string) - i
```

calculates how many substrings can start at the current position.

For example:

```python
string = "BANANA"
```

At index `1`, the character is `A`.

The remaining substring possibilities are:

```text
A
AN
ANA
ANAN
ANANA
```

Therefore:

```python
possible_substr = 6 - 1
possible_substr = 5
```

Kevin gets 5 points because the character at index 1 is a vowel.

The same calculation is used for Stuart when the character is a consonant.

```python
else:
    possible_substring = len(string) - i
    stuart_score += possible_substring
```

### 5. Comparing the scores

```python
if kevin_score == stuart_score:
    print("Draw")

elif kevin_score > stuart_score:
    print(f"Kevin {kevin_score}")

else:
    print(f"Stuart {stuart_score}")
```

After calculating both scores:

- If both scores are equal, print `Draw`.
- If Kevin's score is higher, Kevin wins.
- Otherwise, Stuart wins.

---

## ⏱️ Time and Space Complexity

Let `n` be the length of the input string.

| Complexity | Explanation |
|---|---|
| **Time Complexity** | O(n) |
| **Space Complexity** | O(1) auxiliary space |

- **Time:** We traverse the string only once. Each iteration performs a constant amount of work.
- **Space:** We use only a fixed number of variables to store the scores and temporary values.

This approach is efficient because we calculate substring counts mathematically instead of generating all possible substrings.

---

## 🛠️ Concepts Covered

- String traversal
- `for` loops and `range()`
- `if`, `elif`, and `else`
- String indexing
- Vowel and consonant checking
- `len()` function
- Substring counting
- Score calculation
- Time and space complexity

---

## 📚 What I Learned

By solving this problem, I understood how to count possible substrings without actually creating them.

I also learned how the remaining string length can be used to calculate the number of substrings starting at each position.

Most importantly, I understood how to optimize a string problem by using mathematical logic instead of generating every possible substring.

---

⭐ **Practising consistently and understanding the logic behind every line of code!**
