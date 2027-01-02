# 🔢 Reduce Function — HackerRank Python Solution

## 🔗 Problem Link

[View Problem on HackerRank](https://www.hackerrank.com/challenges/reduce-function/problem)

## 🔍 Understanding the Problem

In this problem, we are given a list of fractions.

Our task is to multiply all the given fractions together and return the final result as two separate values:

- Numerator
- Denominator

For example:

Suppose we are given two fractions:

2/3 and 4/5

We need to multiply them:

```text
(2/3) × (4/5)

= (2 × 4) / (3 × 5)

= 8/15
```

Here:

- 8 is the numerator.
- 15 is the denominator.

We need to perform this multiplication using Python's `reduce()` function and the `Fraction` class.

## 💡 My Approach: Fraction Class and reduce() Function

I used the `Fraction` class from the `fractions` module to create fraction objects.

Then, I used the `reduce()` function from the `functools` module to multiply all the fractions together.

Instead of manually multiplying each fraction using a loop, `reduce()` repeatedly applies the multiplication operation until only one final fraction remains.

### 1. Importing Required Modules

```python
from fractions import Fraction
from functools import reduce
```

We import two modules to solve this problem.

**fractions module**

The `fractions` module is a built-in Python module used to work with rational numbers.

It provides the `Fraction` class, which allows us to create fractions and automatically simplify them.

For example:

```python
from fractions import Fraction

a = Fraction(4, 8)
print(a)
```

Output:

```text
1/2
```

Here, Python automatically simplifies 4/8 into 1/2.

**functools module**

The `functools` module provides higher-order functions that work with other functions.

One of these functions is `reduce()`.

We use `reduce()` to repeatedly apply an operation to the elements of an iterable.

### 2. Understanding the reduce() Function

The `reduce()` function applies a function to two elements at a time and continues using the previous result until only one final value remains.

Syntax:

```python
reduce(function, iterable)
```

Understanding the parameters:

- `function` defines the operation we want to perform.
- `iterable` contains the values on which we want to perform the operation.

For example:

```python
from functools import reduce

numbers = [2, 3, 4]

result = reduce(lambda a, b: a * b, numbers)

print(result)
```

Step-by-step execution:

First multiplication:

```text
2 × 3 = 6
```

Second multiplication:

```text
6 × 4 = 24
```

Output:

```text
24
```

Notice that `reduce()` uses the result of the previous operation in the next calculation.

### 3. Creating the product() Function

```python
def product(fracs):
```

Here, we define a function named `product()`.

- `product` is the function name.
- `fracs` is the parameter that receives the list of Fraction objects.

The purpose of this function is to multiply all the fractions and return the final numerator and denominator.

### 4. Multiplying Fractions Using reduce() and lambda

```python
t = reduce(lambda a, b: a * b, fracs)
```

This is the main line of our solution.

Let's understand each part.

**lambda a, b:**

A lambda function is a small anonymous function that can take multiple arguments but contains a single expression.

Here:

- `a` represents the first fraction.
- `b` represents the second fraction.
- `a * b` multiplies both fractions.

**reduce():**

The `reduce()` function repeatedly applies this lambda function to the fractions stored in `fracs`.

For example, suppose:

```python
fracs = [Fraction(2, 3), Fraction(4, 5)]
```

The calculation becomes:

```text
First multiplication:

2/3 × 4/5 = 8/15
```

The final result is stored in variable `t`.

If more fractions are present, `reduce()` continues multiplying them using the previous result.

### 5. Returning Numerator and Denominator

```python
return t.numerator, t.denominator
```

Here, we use two properties of the `Fraction` class.

**t.numerator**

Returns the numerator of the fraction.

**t.denominator**

Returns the denominator of the fraction.

For example:

```python
t = Fraction(8, 15)

print(t.numerator)
print(t.denominator)
```

Output:

```text
8
15
```

The `return` statement returns both values together as a tuple:

```python
(8, 15)
```

Python knows which value is the numerator and which is the denominator because we explicitly access the corresponding properties.

### 6. Main Execution Block

```python
if __name__ == '__main__':
```

This condition checks whether the Python file is being executed directly.

If it is executed directly, the code inside this block runs.

### 7. Taking Input

```python
n = int(input())

fracs = []
```

Understanding each line:

**n = int(input())**

- `input()` takes input from the user.
- `int()` converts the input into an integer.
- `n` stores the total number of fractions.

For example:

```text
2
```

This means we need to enter two fractions.

**fracs = []**

We create an empty list named `fracs`.

We will store all the Fraction objects inside this list.

### 8. Using a for Loop to Create Fractions

```python
for i in range(n):
    ND = Fraction(*map(int, input().split()))
    fracs.append(ND)
```

Let's understand each line.

**for i in range(n):**

The loop runs `n` times.

If `n = 2`, the loop executes two times because we need to enter two fractions.

\**ND = Fraction(map(int, input().split()))*

This line combines several Python concepts.

Let's break it down.

**input()**

Takes a complete line from the user.

Example:

```text
2 3
```

**split()**

Separates the input into individual strings.

```python
input().split()
```

Result:

```python
['2', '3']
```

**map(int, ...)**

The `map()` function applies `int()` to every item.

```python
map(int, ['2', '3'])
```

It converts the string values into integers.

The resulting values are:

```text
2, 3
```

**Unpacking operator (\*)**

The `*` operator unpacks the values and passes them as separate arguments.

For example:

```python
Fraction(*map(int, input().split()))
```

When the input is:

```text
2 3
```

It works like:

```python
Fraction(2, 3)
```

The `Fraction` class creates the fraction 2/3.

**fracs.append(ND)**

The `append()` method adds the newly created Fraction object to the end of the list.

After entering two fractions, the list contains:

```python
[Fraction(2, 3), Fraction(4, 5)]
```

### 9. Calling the product() Function

```python
result = product(fracs)
```

Here, we pass the complete list of fractions to the `product()` function.

Inside the function:

1. `reduce()` multiplies all the fractions.
2. The final fraction is stored in `t`.
3. `t.numerator` extracts the numerator.
4. `t.denominator` extracts the denominator.

The function returns both values as a tuple.

For our example:

```python
result = (8, 15)
```

### 10. Printing the Final Result

```python
print(*result)
```

Here, we use the unpacking operator `*` again.

It unpacks the tuple and passes its values as separate arguments to `print()`.

Without unpacking:

```python
print(result)
```

Output:

```text
(8, 15)
```

With unpacking:

```python
print(*result)
```

Output:

```text
8 15
```

This is why we use `*result` in the final print statement.

## 🧪 Example

**Input:**

```text
2
2 3
4 5
```

**Step-by-step execution:**

**Step 1:** The first input tells us that there are two fractions.

```python
n = 2
```

**Step 2:** We enter the first fraction.

```text
2 3
```

Python creates:

```python
Fraction(2, 3)
```

**Step 3:** We enter the second fraction.

```text
4 5
```

Python creates:

```python
Fraction(4, 5)
```

**Step 4:** Both fractions are stored in the list.

```python
fracs = [Fraction(2, 3), Fraction(4, 5)]
```

**Step 5:** The `reduce()` function multiplies both fractions.

```text
(2/3) × (4/5)

= (2 × 4) / (3 × 5)

= 8/15
```

**Step 6:** We access the numerator and denominator.

```python
t.numerator   # 8
t.denominator # 15
```

**Final Output:**

```text
8 15
```

## ⚙️ Complexity Analysis

Let `n` represent the total number of fractions.

**Time Complexity: O(n)**

- The `for` loop runs `n` times to create the fractions.
- The `reduce()` function performs `n - 1` multiplication operations when the list is non-empty.
- Therefore, the number of operations grows linearly with the number of fractions.

**Auxiliary Space Complexity: O(n)**

- We store all `n` Fraction objects inside the `fracs` list.
- Therefore, the space required grows linearly with the number of fractions.

## 📚 Python Concepts Covered

- `fractions` module
- `Fraction` class
- `functools` module
- `reduce()` function
- Lambda functions
- Multiplication of fractions
- `map()` and `split()`
- `input()` and `int()`
- `append()` method
- Argument unpacking (`*`)
- `numerator` and `denominator` properties
- Returning multiple values from a function
- Tuples

## 🎯 What I Learned

This problem helped me understand how Python's built-in modules and functional programming tools work together.

My biggest learning was understanding how the `reduce()` function repeatedly applies an operation to multiple elements and uses the previous result in the next calculation.

I also learned how the `Fraction` class automatically handles fraction calculations and simplification.

Another important concept I understood was how `map()` and the unpacking operator (`*`) work together to convert input values and pass them as separate arguments to a function.

One more step forward in my Python and problem-solving journey! 🚀
