# Python Functions and Error Handling

## 1. Functions

A function is a reusable block of code that performs a task. Define it with `def`; its body runs when the function is called.

### Function declarations, return values, and docstrings

```python
def add(a, b):
    """Return the sum of two numbers."""
    return a + b

result = add(10, 5)
print(result)  # 15
```

- Parameters are names in the definition; arguments are values passed by the caller.
- `return` sends a value back and ends that function call.
- `print()` displays a value; it does not return that displayed value.
- A docstring is the optional documentation string immediately inside a function.

### Positional and keyword arguments

```python
def introduce(name, age):
    print(f"{name} is {age} years old.")

introduce("Asha", 21)             # positional: matched by order
introduce(age=21, name="Asha")    # keyword: matched by name
```

Positional arguments must appear before keyword arguments in a call.

### `*args`

Collects extra positional arguments into a tuple.

```python
def total(*numbers):
    print(numbers)  # tuple
    return sum(numbers)

print(total(10, 20, 30))  # 60
```

The name `args` is conventional; the `*` performs the collection.

### `**kwargs`

Collects extra keyword arguments into a dictionary.

```python
def show_profile(**details):
    for key, value in details.items():
        print(key, value)

show_profile(name="Asha", city="Ahmedabad")
```

The name `kwargs` is conventional; the `**` performs the collection.

### Default parameters

Used when the caller omits an argument.

```python
def greet(name, message="Welcome"):
    return f"{message}, {name}!"

print(greet("Asha"))
print(greet("Asha", "Good morning"))
```

Default values are evaluated once when the `def` statement executes. Avoid mutable defaults such as `[]` when you expect a fresh list per call.

```python
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

### Lambda functions

A lambda is an anonymous function containing one expression. The expression's value is returned automatically.

```python
square = lambda number: number ** 2
print(square(5))  # 25

students.sort(key=lambda student: student["score"])
```

Use lambdas for short callbacks or key functions. Use `def` for more complex logic or reusable functions that need a docstring.

### Scope: local, global, and nonlocal

Scope determines where a name can be accessed.

- Names assigned inside a function are local by default.
- Module-level names are global to that module.
- `global` allows reassignment of a module-level name.
- `nonlocal` allows reassignment of a name in the nearest enclosing function scope.

```python
count = 0

def increment():
    global count
    count += 1
```

Prefer arguments and return values over changing global state; they make functions easier to test and understand.

## 2. Error Handling

Exceptions represent errors or other exceptional conditions that occur while a program runs. Handling them lets a program respond to expected failures.

### `try`, `except`, `else`, and `finally`

- `try`: code that may raise an exception.
- `except`: handles a matching exception.
- `else`: runs only when the `try` block completes without an exception.
- `finally`: runs whether an exception occurred or not; commonly used for cleanup.

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
except ValueError:
    print("Enter a valid integer.")
except ZeroDivisionError:
    print("Number must not be zero.")
else:
    print("Result:", result)
finally:
    print("Execution finished.")
```

Catch specific exceptions where possible. A broad `except Exception` can hide programming errors if used carelessly.

### Raising exceptions

Use `raise` to signal a failure condition to the caller.

```python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive.")
    if amount > balance:
        raise ValueError("Insufficient balance.")
    return balance - amount
```

A bare `raise` inside an `except` block re-raises the currently handled exception.

### Custom exception classes

Subclass `Exception` to create an application-specific exception type.

```python
class InsufficientFundsError(Exception):
    """Raised when an account has insufficient funds."""

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError("Not enough funds.")
    return balance - amount

try:
    withdraw(500, 700)
except InsufficientFundsError as error:
    print("Transaction failed:", error)
```

Custom exceptions let callers distinguish domain-specific failures from unrelated errors.

## 3. Quick comparison

| Feature | Purpose |
|---|---|
| `def` | Define a named function |
| `return` | Send a result to the caller |
| Positional arguments | Match by order |
| Keyword arguments | Match by parameter name |
| `*args` | Collect extra positional arguments into a tuple |
| `**kwargs` | Collect extra keyword arguments into a dictionary |
| Default parameter | Supply a fallback value |
| `lambda` | Create a short single-expression function |
| `global` / `nonlocal` | Reassign names in outer scopes |
| `try` / `except` | Handle exceptions |
| `else` | Run when `try` succeeds |
| `finally` | Run cleanup code regardless of outcome |
| `raise` | Signal an exception |
| Custom exception | Represent an application-specific failure |

## 4. Key points

- Defining a function does not execute it; calling it does.
- `print()` and `return` are not interchangeable.
- `*args` is a tuple; `**kwargs` is a dictionary.
- Required parameters should come before parameters with defaults.
- Avoid mutable default arguments unless shared state is intentional.
- Prefer specific exception handling.
- Use `finally` for cleanup.
- Use custom exceptions when built-in types do not clearly describe the failure.
