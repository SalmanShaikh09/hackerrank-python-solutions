# 📋 Python Lists — HackerRank Python Solution

A Python solution to the **Python Lists** problem on HackerRank.

This problem helped me understand Python list methods, command-based operations, conditional statements, and how to modify a list dynamically.

**Problem Link:** [Python Lists – HackerRank](https://www.hackerrank.com/challenges/python-lists/problem)

---

## 🧠 Understanding the Problem

We are given an empty list and an integer `N`, representing the number of commands.

We need to perform different operations on the list based on the commands received.

The available commands are:

| Command | Description |
|---|---|
| `insert i e` | Insert integer `e` at index `i`. |
| `print` | Print the current list. |
| `remove e` | Remove the first occurrence of integer `e`. |
| `append e` | Add integer `e` at the end of the list. |
| `sort` | Sort the list in ascending order. |
| `pop` | Remove the last element. |
| `reverse` | Reverse the list. |

---

## 💡 My Approach

I used a `for` loop to process the given number of commands.

My approach:

1. Take the number of commands as input.
2. Create an empty list.
3. Use a loop to receive each command.
4. Use `split()` to separate the command and its arguments.
5. Check the command using `if` and `elif`.
6. Execute the corresponding list method.
7. Print the list whenever the `print` command is received.

---

## 🔍 Code Explanation

### 1. Taking input and creating an empty list

```python
N = int(input())
my_list = []
```

- `N` stores the total number of commands.
- `my_list` is an empty list where all operations will be performed.

### 2. Processing commands using a loop

```python
for i in range(N):
    command = input().split()
```

The loop runs `N` times.

The `split()` method separates the command and its arguments.

For example:

```python
command = "insert 0 5".split()
```

Result:

```python
['insert', '0', '5']
```

Now we can access each part using its index.

### 3. Insert operation

```python
if command[0] == "insert":
    my_list.insert(int(command[1]), int(command[2]))
```

The `insert()` method adds an element at a specified index.

Example:

```python
my_list = [1, 2, 3]

my_list.insert(1, 10)

print(my_list)
```

Output:

```python
[1, 10, 2, 3]
```

### 4. Print operation

```python
elif command[0] == "print":
    print(my_list)
```

Prints the current contents of the list.

### 5. Remove operation

```python
elif command[0] == "remove":
    my_list.remove(int(command[1]))
```

The `remove()` method deletes the first occurrence of the specified value.

Example:

```python
my_list = [1, 2, 3, 2]

my_list.remove(2)

print(my_list)
```

Output:

```python
[1, 3, 2]
```

### 6. Append operation

```python
elif command[0] == "append":
    my_list.append(int(command[1]))
```

The `append()` method adds an element at the end of the list.

Example:

```python
my_list = [1, 2]

my_list.append(3)

print(my_list)
```

Output:

```python
[1, 2, 3]
```

### 7. Sort operation

```python
elif command[0] == "sort":
    my_list.sort()
```

The `sort()` method arranges the elements in ascending order.

Example:

```python
my_list = [5, 2, 8, 1]

my_list.sort()

print(my_list)
```

Output:

```python
[1, 2, 5, 8]
```

### 8. Pop operation

```python
elif command[0] == "pop":
    my_list.pop()
```

The `pop()` method removes the last element from the list when no index is provided.

Example:

```python
my_list = [10, 20, 30]

my_list.pop()

print(my_list)
```

Output:

```python
[10, 20]
```

### 9. Reverse operation

```python
elif command[0] == "reverse":
    my_list.reverse()
```

The `reverse()` method reverses the order of elements in the list.

Example:

```python
my_list = [1, 2, 3]

my_list.reverse()

print(my_list)
```

Output:

```python
[3, 2, 1]
```

---

## ⏱️ Time and Space Complexity

Let `n` be the current number of elements in the list.

| Operation | Time Complexity |
|---|---|
| `insert()` | O(n) |
| `print()` | O(n) |
| `remove()` | O(n) |
| `append()` | O(1) amortized |
| `sort()` | O(n log n) |
| `pop()` | O(1) |
| `reverse()` | O(n) |

**Space Complexity:** O(n) for storing the list elements.

The actual time complexity depends on which commands are executed and how many elements are present in the list.

---

## 🛠️ Concepts Covered

- Python Lists
- List methods
- `insert()` method
- `append()` method
- `remove()` method
- `sort()` method
- `pop()` method
- `reverse()` method
- `split()` method
- Type conversion using `int()`
- `for` loops
- Conditional statements

---

## 📚 What I Learned

By solving this problem, I improved my understanding of Python list methods and how different operations modify a list.

I also learned how to process user commands using loops and conditional statements, and how to use `split()` to separate commands and their arguments.

---

⭐ **Practising consistently and understanding the logic behind every line of code!**
