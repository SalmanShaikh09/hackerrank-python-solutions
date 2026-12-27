# 🧱 Piling Up! — HackerRank Python Solution

---

## 🎯 Problem Description

You are given a horizontal row of cubes, where each cube has a particular side length.

Your task is to arrange all the cubes into a vertical pile while following two important rules:

1. You can only pick a cube from either the **leftmost or rightmost end** of the remaining row.
2. Every new cube placed on the pile must be **smaller than or equal to the cube below it**.

You need to determine whether it is possible to use all the cubes and create a valid vertical pile.

**Expected Output:**

- `Yes` if all cubes can be successfully arranged.
- `No` if it is impossible.

🔗 **Problem Link:** [HackerRank – Piling Up!](https://www.hackerrank.com/challenges/piling-up/problem)

---

## 💡 Approach: Two Pointers + Greedy Algorithm

I solved this problem using the **Two Pointers technique** combined with a **Greedy Algorithm**, without using any additional data structure such as `deque`.

The main idea is to examine the cubes at both ends and select a valid cube while maintaining the stacking condition.

### 1. Initialize Two Pointers

```python
left = 0
right = n - 1
```

- `left = 0` → Points to the first element of the list.
- `right = n - 1` → Points to the last element of the list.

Instead of removing elements from the list, I move these pointers towards each other after selecting a cube.

### 2. Maintain the Previous Cube

```python
last_cube = float('inf')
```

This variable stores the size of the previously selected cube.

Initially, it is set to infinity because the first cube can have any size.

Every newly selected cube must satisfy this condition:

```python
selected_cube <= last_cube
```

This ensures that every new cube is smaller than or equal to the cube placed below it.

### 3. Apply the Greedy Strategy

At every iteration, I compare the leftmost and rightmost available cubes.

There are three possible situations:

**Case 1: Select the left cube**

If the left cube is greater than or equal to the right cube and it also satisfies the stacking condition, select the left cube.

**Case 2: Select the right cube**

If the right cube satisfies the stacking condition, select the right cube.

**Case 3: Select the left cube as an alternative**

If the right cube cannot be selected, check whether the left cube satisfies the stacking condition.

If neither cube can be selected, terminate the loop using `break`.

After selecting a cube:

- Update `last_cube` with the selected cube's size.
- Move the corresponding pointer.

### 4. Check the Final Result

```python
if left > right:
    print("Yes")
else:
    print("No")
```

If `left` crosses `right`, it means all cubes have been successfully selected.

Otherwise, some cubes remain, meaning a valid pile could not be completed.

---

## 🔍 Dry Run Example

**Input:**

```text
1
6
4 3 2 1 3 5
```

**Initial Values:**

```python
left = 0
right = 5
last_cube = float('inf')
```

Original list:

```python
[4, 3, 2, 1, 3, 5]
```

### Step-by-Step Execution

| Iteration | Left Cube | Right Cube | Selected Cube | Last Cube |
|---|---:|---:|---|---:|
| 1 | 4 | 5 | 5 (Right) | 5 |
| 2 | 4 | 3 | 4 (Left) | 4 |
| 3 | 3 | 3 | 3 (Left) | 3 |
| 4 | 2 | 3 | 3 (Right) | 3 |
| 5 | 2 | 1 | 2 (Left) | 2 |
| 6 | 1 | 1 | 1 (Left) | 1 |

**Selection Order:**

```text
5 → 4 → 3 → 3 → 2 → 1
```

Every selected cube is smaller than or equal to the previously selected cube.

After all iterations:

```python
left = 6
right = 5
```

Since `left > right`, all cubes have been successfully selected.

**Output:**

```text
Yes
```

---

## 💻 Python Solution

```python
T = int(input())

for i in range(T):
    n = int(input())
    block = list(map(int, input().split()))

    left = 0
    right = n - 1

    last_cube = float('inf')

    while left <= right:

        if block[left] >= block[right] and block[left] <= last_cube:
            last_cube = block[left]
            left += 1

        elif block[right] <= last_cube:
            last_cube = block[right]
            right -= 1

        elif block[left] <= last_cube:
            last_cube = block[left]
            left += 1

        else:
            break

    if left > right:
        print("Yes")
    else:
        print("No")
```

---

## ⚙️ Complexity Analysis

### Time Complexity: O(n) per test case

- Each iteration selects exactly one cube.
- Every selection moves either the `left` or `right` pointer.
- Both pointers move towards each other.
- Every cube is processed at most once.

Therefore, the time complexity is **O(n)** per test case.

### Auxiliary Space Complexity: O(1)

- Two pointers (`left` and `right`) are maintained.
- One variable (`last_cube`) stores the previously selected cube.
- No additional data structure is required for the algorithm.

Therefore, the auxiliary space complexity is **O(1)**.

*Note: The input list itself requires O(n) space. O(1) refers to the additional working space used by the algorithm.*

---

## 📚 Key Concepts Learned

**1. Two Pointers**

- Processing elements from both ends of a list.
- Moving pointers towards each other.
- Avoiding unnecessary list modifications.

**2. Greedy Algorithm**

- Making a valid choice at each step.
- Selecting the larger available cube whenever it fits.
- Choosing the alternative end when the larger cube cannot be selected.

**3. Conditional Statements**

- Using `if`, `elif`, and `else` to handle multiple conditions.
- Understanding how condition order affects program execution.

**4. Loop Control**

- Using `while` to process elements dynamically.
- Using `break` when no valid selection is possible.

**5. Infinity in Python**

- Understanding `float('inf')`.
- Using infinity as an initial comparison value.

**6. Dry Run and Debugging**

- Tracking variable changes at every iteration.
- Understanding how pointers move.
- Identifying logical errors through manual execution.

---

## 🚀 What I Learned

This problem helped me understand how the Two Pointers technique can solve problems efficiently without repeatedly modifying a list.

I also learned how a Greedy Algorithm makes locally optimal choices while respecting the constraints of a problem.

The most important lesson for me was understanding how to make decisions when multiple choices are available and how to track those decisions using variables.

**My Key Takeaway:**

Good problem-solving is not just about writing code. It is about understanding the problem, identifying the right approach, breaking down the logic, and testing every possible situation.

---

⭐ If you find this solution helpful, feel free to explore my other Python and HackerRank solutions in this repository.

**GitHub Repository:** [HackerRank Python Solutions](https://github.com/SalmanShaikh09/hackerrank-python-solutions)

**Python File:** [View piling_up.py](piling_up.py)

