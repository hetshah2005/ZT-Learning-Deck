# Python Basics --- Notes

These notes explain the topics separately with focused snippets. The
complete runnable demonstrations are in `python_fundamentals.py`.

## 1. Introduction & Setup

### 1.1 Environment configuration

Preparing the tools and project structure needed to develop Python
applications.

-   **Python interpreter:** Executes Python code. Check it with
    `python --version` or `python3 --version`.
-   **Editor / IDE:** VS Code or PyCharm helps write, navigate, and
    debug code.
-   **Project folder:** Keeps source code and configuration organized.

Example:

``` text
python-basics/
├── .venv/
├── main.py
└── requirements.txt
```

A consistent setup makes projects easier to run, maintain, and share.

### 1.2 Virtual environments (`venv`, Poetry)

A virtual environment isolates one project's installed packages from
another project's packages. For example, two projects can use different
Django versions without sharing one installation.

**Create a `venv`:**

``` bash
python3 -m venv .venv
```

**Activate on macOS/Linux:**

``` bash
source .venv/bin/activate
```

**Activate on Windows PowerShell:**

``` powershell
.venv\Scripts\Activate.ps1
```

**Deactivate:**

``` bash
deactivate
```

`venv` is Python's built-in environment creator. Poetry is a
project/dependency manager that manages dependency declarations and lock
files and can manage virtual environments.

``` bash
poetry init
poetry add requests
poetry install
poetry run python main.py
```

**Difference:** `venv` isolates packages. Poetry manages project
dependencies and can manage the environment. Poetry is not a Python
interpreter.

### 1.3 Package installation (`pip`)

`pip` installs and uninstalls packages, commonly from PyPI (Python
Package Index).

Prefer `python -m pip` to ensure pip runs through the selected Python
interpreter.

``` bash
python -m pip install requests
python -m pip list
python -m pip show requests
python -m pip uninstall requests
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
```

  Term                 Purpose
  -------------------- ---------------------------------------
  Python interpreter   Executes Python code
  `venv`               Isolates project packages
  Poetry               Manages dependencies and environments
  `pip`                Installs and uninstalls packages
  PyPI                 Hosts Python packages
  `requirements.txt`   Records package requirements

------------------------------------------------------------------------

## 2. Core Concepts

### 2.1 Variables and assignment

A variable is a name bound to an object. Python does not require a type
keyword when assigning a variable.

``` python
age = 21
name = "Alex"
price = 19.99
is_active = True
result = None
```

Python is dynamically typed: a name can later refer to an object of
another type.

``` python
value = 10
value = "Python"
```

The type belongs to the object, not permanently to the variable name.

**Multiple assignment and unpacking:**

``` python
first, second = 10, 20
x = y = 0
first, second = second, first  # swap
```

**Naming rules:** - Names can contain letters, digits, and
underscores. - A name cannot start with a digit. - Names are
case-sensitive. - Keywords such as `if`, `for`, and `class` cannot be
variable names. - `snake_case` is the usual naming convention.

**Type annotations:**

``` python
age: int = 21
name: str = "Alex"
```

Annotations communicate intended types to readers and tools; Python does
not normally enforce them at runtime.

### 2.2 Data types

A data type describes the kind of value an object represents and the
operations it supports.

  Type         Meaning                 Example
  ------------ ----------------------- -----------------
  `int`        Integer                 `42`
  `float`      Floating-point number   `3.14`
  `str`        Text                    `"hello"`
  `bool`       Boolean                 `True`, `False`
  `NoneType`   Absence of a value      `None`

Check types:

``` python
value = 42
print(type(value))
print(isinstance(value, int))
```

**Numeric operators:**

``` python
a, b = 10, 3
a + b   # addition
a - b   # subtraction
a * b   # multiplication
a / b   # division (float result)
a // b  # floor division
a % b   # remainder
a ** b  # exponentiation
```

**Strings:**

``` python
text = "Python"
text[0]          # indexing: 'P'
text[-1]         # last character
text[1:4]        # slicing: 'yth'
len(text)        # length
text.lower()
text.upper()
text.strip()
text.replace("Py", "J")
"Py" in text     # membership
"Hello " + text  # concatenation
"ha" * 3         # repetition
```

Strings are immutable: string operations produce new strings rather than
changing the original in place.

**Collection types:**

  Type      Characteristics                           Example
  --------- ----------------------------------------- --------------------
  `list`    Ordered, mutable                          `[1, 2, 3]`
  `tuple`   Ordered, immutable                        `(1, 2, 3)`
  `set`     Unique elements, no positional indexing   `{1, 2, 3}`
  `dict`    Key-value mapping                         `{"name": "Alex"}`

``` python
# List: mutable
items = [10, 20]
items.append(30)
items.extend([40, 50])
items.insert(0, 5)
items.remove(20)
last = items.pop()
items[0] = 99
items.sort()
items.reverse()
copy_of_items = items.copy()
items.clear()

# Tuple: immutable
point = (10, 20)
x, y = point
point.count(10)
point.index(20)

# Set: unique values
unique = {1, 2, 2, 3}
unique.add(4)
unique.discard(99)  # no error if missing
other = {3, 4, 5}
unique | other  # union
unique & other  # intersection
unique - other  # difference
unique ^ other  # symmetric difference

# Dictionary: key-value pairs
student = {"name": "Alex", "age": 21}
student["age"] = 22
student["grade"] = "A"
student.get("name")
student.keys()
student.values()
student.items()
student.pop("grade")
```

### 2.3 Type casting

Type casting converts a value from one type to another.

``` python
int("25")          # string -> integer
float("3.14")      # string -> float
str(25)            # integer -> string
bool(1)            # integer -> boolean
list("cat")        # string -> list of characters
tuple([1, 2])      # list -> tuple
set([1, 1, 2])     # list -> set
dict([("a", 1)])   # pairs -> dictionary
```

Conversion can fail:

``` python
int("hello")  # ValueError
int("3.5")    # ValueError
```

To parse a decimal string:

``` python
int(float("3.5"))  # 3; fractional part is discarded
```

Common false-like values include `False`, `None`, `0`, `0.0`, `""`,
`[]`, `{}`, and `set()`.

``` python
bool("")       # False
bool("hello")  # True
bool([])       # False
bool([1])      # True
```

Handle invalid user input:

``` python
try:
    number = int("abc")
except ValueError:
    print("Not a valid integer")
```

### 2.4 Basic input and output

`print()` displays values:

``` python
print("Hello")
print("Name:", "Alex", "Age:", 21)
print("red", "green", "blue", sep=" | ")
print("Loading", end="...")
```

-   `sep` separates multiple values (default is a space).
-   `end` is printed after the values (default is a newline).

`input()` reads a line and **always returns a string**:

``` python
name = input("Enter name: ")
age_text = input("Enter age: ")
age = int(age_text)
```

Use f-strings for formatted output:

``` python
name = "Alex"
age = 21
print(f"{name} is {age} years old.")
print(f"Price: {19.5:.2f}")
```

------------------------------------------------------------------------

## 3. Control Flow

### 3.1 Conditional statements (`if`, `elif`, `else`)

Conditions choose which block executes. Python checks branches from top
to bottom and runs only the first matching branch.

``` python
marks = 76

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 40:
    grade = "C"
else:
    grade = "F"
```

**Comparison operators:**

``` python
a == b  # equal
a != b  # not equal
a > b
a < b
a >= b
a <= b
```

**Logical operators:**

``` python
age >= 18 and has_id
is_weekend or is_holiday
not is_blocked
```

-   `and`: both operands must be truthy.
-   `or`: at least one operand must be truthy.
-   `not`: reverses truth value.

`and` and `or` short-circuit: Python may skip evaluating the right
operand when the result is already determined.

**Membership and identity:**

``` python
"Python" in languages
"Go" not in languages
value is None
value is not None
```

Use `is None` for checking `None`; use `==` for value equality.

Empty strings/collections, zero, `False`, and `None` are falsy.
Non-empty strings and collections are generally truthy.

### 3.2 Loops (`for`, `while`)

A `for` loop iterates over items in an iterable:

``` python
languages = ["Python", "JavaScript", "Java"]

for language in languages:
    print(language)
```

`range()` generates a sequence of integers; its stop value is excluded:

``` python
range(5)         # 0, 1, 2, 3, 4
range(1, 5)      # 1, 2, 3, 4
range(1, 10, 2)  # 1, 3, 5, 7, 9
range(5, 0, -1)  # 5, 4, 3, 2, 1
```

Use `enumerate()` to get an index and value:

``` python
for index, language in enumerate(languages, start=1):
    print(index, language)
```

Iterate through dictionary entries:

``` python
student = {"name": "Alex", "age": 21}
for key, value in student.items():
    print(key, value)
```

A `while` loop repeats while its condition is true:

``` python
count = 1
while count <= 3:
    print(count)
    count += 1
```

Ensure the condition can eventually become false, or use a deliberate
exit, otherwise the loop may run forever.

**Nested loops** place one loop inside another:

``` python
for row in range(1, 3):
    for column in range(1, 3):
        print(row, column)
```

### 3.3 Loop control (`break`, `continue`, `pass`)

`break` exits the nearest enclosing loop:

``` python
for number in range(1, 6):
    if number == 3:
        break
    print(number)
```

`continue` skips the rest of the current iteration:

``` python
for number in range(1, 6):
    if number == 3:
        continue
    print(number)
```

`pass` does nothing; it is a placeholder where Python syntax requires a
statement:

``` python
if condition:
    pass  # implement later
```

**Loop `else`:** runs if the loop finishes normally, but not if it exits
through `break`.

``` python
for number in range(3):
    print(number)
else:
    print("Completed without break")
```

  Statement     Behavior
  ------------- --------------------------------------------------
  `break`       Exits the nearest loop
  `continue`    Skips to the next iteration
  `pass`        Does nothing
  Loop `else`   Runs when the loop was not terminated by `break`

------------------------------------------------------------------------

## 4. Key Points to Remember

-   Assignment binds a name to an object; it does not permanently
    declare the name's type.
-   Python is dynamically typed, but operations must still be valid for
    the involved types.
-   `input()` always returns a string.
-   Casting can raise errors such as `ValueError`.
-   Lists are mutable; tuples and strings are immutable.
-   `range()` excludes its stop value.
-   `for` iterates over an iterable; `while` repeats based on a
    condition.
-   `break`, `continue`, and `pass` are different.
-   Indentation defines Python code blocks.

Use the separate `python_fundamentals.py` file for runnable
demonstrations of the topics.
