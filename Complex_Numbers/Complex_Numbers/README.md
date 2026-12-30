# 🔢 Classes: Dealing with Complex Numbers — HackerRank Python Solution

## 🔗 Problem Link

[View Problem on HackerRank](https://www.hackerrank.com/challenges/class-1-dealing-with-complex-numbers/problem)

## 🔍 Understanding the Problem

In this problem, we are given two complex numbers.

A complex number consists of two parts:

- **Real part:** The number before the imaginary component.
- **Imaginary part:** The number multiplied by `i`, where \(i = \sqrt{-1}\).

For example:

```python
2 + 3i
```

Here:
- `2` is the real part.
- `3` is the imaginary part.

We need to perform six operations on two complex numbers:

1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Modulus of the first complex number
6. Modulus of the second complex number

All results must be displayed with exactly two decimal places.

## 💡 My Approach: Classes and Operator Overloading

I created a custom Python class named `Complex` to represent complex numbers.

Instead of performing all calculations outside the class, I defined methods inside the class to handle each mathematical operation.

This approach helped me understand how Python classes and special methods work together.

### 1. Creating the Class

```python
class Complex():
```

A class is a blueprint for creating objects.

Here, `Complex` is the blueprint that defines how a complex number should be stored and how mathematical operations should be performed on it.

For example, we can create two objects:

```python
x = Complex(2, 3)
y = Complex(4, 5)
```

Each object represents a separate complex number.

### 2. Constructor (`__init__`)

```python
def __init__(self, real, imaginary):
    self.real = real
    self.imaginary = imaginary
```

The `__init__()` method is automatically called whenever a new object is created.

Its purpose is to initialize the object's attributes.

**Understanding each parameter:**

- `self` refers to the current object being created.
- `real` receives the real part.
- `imaginary` receives the imaginary part.

For example:

```python
x = Complex(2, 3)
```

Internally:

```python
self.real = 2
self.imaginary = 3
```

Now the object `x` stores:

```text
real = 2
imaginary = 3
```

Similarly:

```python
y = Complex(4, 5)
```

The object `y` stores its own real and imaginary values.

### 3. Addition (`__add__`)

```python
def __add__(self, no):
    real_result = self.real + no.real
    imaginary_result = self.imaginary + no.imaginary

    return Complex(real_result, imaginary_result)
```

The `__add__()` method is a special method that gets called when we use the `+` operator between two objects.

For example:

```python
x + y
```

Python internally calls:

```python
x.__add__(y)
```

**Understanding the calculation:**

Suppose:

```text
x = 2 + 3i
y = 4 + 5i
```

Real part:

```text
2 + 4 = 6
```

Imaginary part:

```text
3 + 5 = 8
```

Therefore:

```text
6 + 8i
```

**Why do we return a new object?**

```python
return Complex(real_result, imaginary_result)
```

This creates a new `Complex` object containing the calculated values.

The original objects `x` and `y` remain unchanged.

### 4. String Representation (`__str__`)

```python
def __str__(self):
```

The `__str__()` method controls how an object is displayed when we use `print()` or `str()`.

For example:

```python
print(x)
```

Python automatically calls:

```python
x.__str__()
```

Without this method, Python would display the object's default representation instead of our formatted complex number.

**Understanding the conditional statements:**

**Case 1: Imaginary part is zero**

```python
if self.imaginary == 0:
    result = f"{self.real:.2f}+0.00i"
```

Example:

```text
5.00+0.00i
```

**Case 2: Real part is zero**

```python
elif self.real == 0:
```

We check whether the imaginary part is positive or negative.

Positive:

```python
result = f"0.00+{self.imaginary:.2f}i"
```

Negative:

```python
result = f"0.00-{abs(self.imaginary):.2f}i"
```

Here, `abs()` returns the positive magnitude of a number.

**Case 3: Imaginary part is positive**

```python
elif self.imaginary > 0:
    result = f"{self.real:.2f}+{self.imaginary:.2f}i"
```

Example:

```text
2.00+3.00i
```

**Case 4: Imaginary part is negative**

```python
else:
    result = f"{self.real:.2f}-{abs(self.imaginary):.2f}i"
```

Example:

```text
2.00-3.00i
```

**Understanding `.2f`:**

In an f-string:

- `f` means formatted string.
- `.2f` means display a floating-point number with exactly two digits after the decimal point.

This ensures the output follows the required format.

### 5. Main Execution Block

```python
if __name__ == '__main__':
```

This condition checks whether the Python file is being executed directly.

If it is executed directly, the code inside this block runs.

### 6. Taking Input

```python
c = map(float, input().split())
d = map(float, input().split())
```

We take two lines of input.

For example:

```text
2 3
4 5
```

**Understanding the operations:**

1. `input()` reads a complete line as a string.
2. `split()` separates the values using whitespace.
3. `map(float, ...)` converts each separated value into a floating-point number.

The `map()` function returns an iterator that provides the converted values when needed.

### 7. Creating Objects Using Unpacking

```python
x = Complex(*c)
y = Complex(*d)
```

The `*` operator unpacks the values from the iterator and passes them as separate arguments.

For example, if `c` provides:

```python
2.0, 3.0
```

Then:

```python
Complex(*c)
```

is equivalent to:

```python
Complex(2.0, 3.0)
```

The constructor receives these values and initializes the object.

### 8. Printing All Results

```python
print(*map(str, [x+y, x-y, x*y, x/y, x.mod(), y.mod()]), sep="\n")
```

This single line performs all six operations and prints their results.

Let's break it down.

**Step 1: Perform the operations**

```python
[x+y, x-y, x*y, x/y, x.mod(), y.mod()]
```

This creates a list containing six `Complex` objects.

**Step 2: Convert objects into strings**

```python
map(str, [...])
```

The `str()` function calls the `__str__()` method of each object.

The `map()` function applies this conversion to every object in the list.

**Step 3: Unpack the results**

```python
*
```

The unpacking operator passes each converted string as a separate argument to `print()`.

**Step 4: Print on separate lines**

```python
sep="\n"
```

The `sep` parameter specifies what should be placed between the printed arguments.

Here, `"\n"` means a new line.

Therefore, all six results are printed on separate lines.

## 🧪 Example

**Input:**

```text
2 1
5 6
```

**Output:**

```text
7.00+7.00i
-3.00-5.00i
4.00+17.00i
0.26-0.11i
2.24+0.00i
7.81+0.00i
```

## ⚙️ Complexity Analysis

Each arithmetic operation performs a fixed number of calculations.

- **Time Complexity:** O(1) per operation.
- **Auxiliary Space Complexity:** O(1) per operation.

The solution performs six operations, so the overall work remains constant for this fixed number of operations.

## 📚 Python Concepts Covered

- Classes and Objects
- Constructor (`__init__`)
- `self` and object attributes
- Special / Magic Methods
- Operator Overloading
- `__add__()`, `__sub__()`, `__mul__()`
- `__truediv__()` and `__str__()`
- Returning new objects from methods
- `math.sqrt()` and `abs()`
- `map()` and `split()`
- Argument unpacking (`*`)
- f-strings and string formatting
- Conditional statements

## 🎯 What I Learned

This problem helped me understand how Python's special methods work behind the scenes.

My biggest learning was that when we use operators such as `+`, `-`, `*`, and `/` between custom objects, Python calls the corresponding special methods automatically.

I also learned how a method can return a new object and how `__str__()` controls the way that object is displayed.

**One more step forward in my Python and Object-Oriented Programming journey! 🚀**
