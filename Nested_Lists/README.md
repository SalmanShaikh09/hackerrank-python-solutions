# 📝 Nested Lists — HackerRank Python Solution

## 🔗 Problem Link

[View Problem on HackerRank](https://www.hackerrank.com/challenges/nested-list/problem)

## 🔍 Understanding the Problem

In this problem, we are given the names and grades of multiple students.

Our task is to find the **second-lowest unique grade** and print the names of all students who have that grade.

There are a few important conditions:

1. Multiple students can have the same grade.
2. We need to find the second-lowest distinct grade, not simply the second element after sorting.
3. If multiple students have the second-lowest grade, we must print all their names.
4. The names must be printed in alphabetical order.

## 💡 My Approach: List Comprehension + Set + Sorting

I solved this problem using a list of lists and Python's built-in functions.

Instead of writing complicated nested loops, I used list comprehensions to extract the grades and names.

### 1. Taking Input and Creating a List

```python
if __name__ == '__main__':
    n = int(input())

    students = []

    for i in range(n):
        name = input()
        score = float(input())

        students.append([name, score])
```

First, we take the number of students as input.

```python
n = int(input())
```

This converts the input into an integer because it represents how many students we have.

Next:

```python
students = []
```

We create an empty list to store the students' names and grades.

Then we use a `for` loop:

```python
for i in range(n):
```

This loop runs once for every student.

Inside the loop:

```python
name = input()
score = float(input())
```

- `name` stores the student's name.
- `score` stores the student's grade as a floating-point number.

Finally:

```python
students.append([name, score])
```

The `append()` method adds the student's name and grade together as a nested list.

For example, if we have three students, the list may look like this:

```python
students = [
    ['Harry', 37.21],
    ['Berry', 37.21],
    ['Tina', 37.2]
]
```

Here, each inner list represents one student.

- `student[0]` gives the student's name.
- `student[1]` gives the student's grade.

### 2. Extracting All Grades Using List Comprehension

```python
grades = [student[1] for student in students]
```

Here, I used list comprehension to extract only the grades from the nested list.

Let's understand it:

- `for student in students` iterates through every student's record.
- `student[1]` accesses the grade of the current student.

For example:

```python
students = [
    ['Harry', 37.21],
    ['Berry', 37.21],
    ['Tina', 37.2]
]
```

After executing the list comprehension:

```python
grades = [37.21, 37.21, 37.2]
```

Now we have a separate list containing only the grades.

### 3. Removing Duplicate Grades and Sorting

```python
unique_grades = sorted(set(grades))
```

This line combines two important Python functions: `set()` and `sorted()`.

**Understanding `set()`:**

A set is a collection that stores unique elements.

It automatically removes duplicate values.

For example:

```python
grades = [37.21, 37.21, 37.2, 39.0, 39.0]
```

When we write:

```python
set(grades)
```

The duplicate grades are removed.

The resulting set contains:

```python
{37.21, 37.2, 39.0}
```

**Understanding `sorted()`:**

The `sorted()` function arranges the elements in ascending order by default.

For example:

```python
sorted([37.21, 37.2, 39.0])
```

Result:

```python
[37.2, 37.21, 39.0]
```

**Combining both functions:**

```python
unique_grades = sorted(set(grades))
```

First, `set()` removes duplicates.

Then, `sorted()` arranges the remaining grades in ascending order.

Now we have:

```python
unique_grades = [37.2, 37.21, 39.0]
```

### 4. Finding the Second-Lowest Grade

```python
second_lowest = unique_grades[1]
```

Since the grades are already sorted in ascending order and duplicates have been removed, we can access the second-lowest grade using index `1`.

Remember:

- Index `0` contains the lowest grade.
- Index `1` contains the second-lowest grade.

For example:

```python
unique_grades = [37.2, 37.21, 39.0]
```

Therefore:

```python
second_lowest = unique_grades[1]
```

Result:

```python
second_lowest = 37.21
```

### 5. Finding the Names of Students

```python
names = [
    student[0]
    for student in students
    if student[1] == second_lowest
]
```

Here, I used list comprehension with a condition to find the names of students whose grades match the second-lowest grade.

Let's understand each part:

- `for student in students` iterates through every student's record.
- `student[1] == second_lowest` checks whether the student's grade matches the second-lowest grade.
- `student[0]` selects the student's name only when the condition is true.

For example:

```python
students = [
    ['Harry', 37.21],
    ['Berry', 37.21],
    ['Tina', 37.2],
    ['Akriti', 41.0]
]
```

And:

```python
second_lowest = 37.21
```

The condition selects Harry and Berry because both have the second-lowest grade.

Result:

```python
names = ['Harry', 'Berry']
```

### 6. Sorting Names Alphabetically

```python
names.sort()
```

The `sort()` method arranges the names in alphabetical order.

For example:

```python
names = ['Harry', 'Berry']
```

After sorting:

```python
names = ['Berry', 'Harry']
```

This ensures that the names are printed in the required alphabetical order.

### 7. Printing the Final Result

```python
for name in names:
    print(name)
```

Finally, we use a `for` loop to iterate through the sorted names.

The `print()` statement displays each name on a separate line.

## 🧪 Example

**Input:**

```text
5
Harry
37.21
Berry
37.21
Tina
37.2
Akriti
41
Harsh
39
```

**Output:**

```text
Berry
Harry
```

**Explanation:**

The grades are:

```python
[37.21, 37.21, 37.2, 41.0, 39.0]
```

After removing duplicates and sorting:

```python
[37.2, 37.21, 39.0, 41.0]
```

The second-lowest grade is:

```python
37.21
```

Both Berry and Harry have this grade.

After alphabetical sorting, the final output is:

```text
Berry
Harry
```

## ⚙️ Complexity Analysis

Let `n` represent the number of students.

- **Time Complexity:** O(n log n), because sorting the unique grades takes O(n log n) in the worst case. Sorting the selected names also takes at most O(n log n).
- **Auxiliary Space Complexity:** O(n), because we store the students, grades, unique grades, and selected names.

## 📚 Python Concepts Covered

- Nested Lists
- List of Lists
- List Comprehension
- `append()` method
- `set()` function
- `sorted()` function
- `sort()` method
- List Indexing
- Conditional Statements
- `for` Loop
- Extracting Data from Nested Lists

## 🎯 What I Learned

This problem helped me understand how to work with nested lists and extract specific information using list comprehensions.

My biggest takeaway was learning how to combine `set()` and `sorted()` to find the second-lowest unique value without manually comparing every grade.

I also improved my understanding of how list comprehension can make code shorter and easier to read.

**One more step forward in my Python problem-solving journey! 🚀**
