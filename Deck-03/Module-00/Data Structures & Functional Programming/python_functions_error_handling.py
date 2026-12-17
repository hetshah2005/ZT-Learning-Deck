"""
Python Functions and Error Handling
Run: python python_functions_error_handling.py

Each concept has its own heading and spacing for readable terminal output.
"""


def section(title):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


# 1. FUNCTION DECLARATIONS, RETURN VALUES, AND DOCSTRINGS

def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def greet():
    """Display a greeting."""
    print("Hello! Welcome to Python functions.")


def declarations_demo():
    section("1. FUNCTION DECLARATIONS")
    greet()
    print("Returned result from add(10, 5):", add(10, 5))
    print("Docstring:", add.__doc__)


# 2. POSITIONAL AND KEYWORD ARGUMENTS

def introduce(name, age, city):
    print(f"{name} is {age} years old and lives in {city}.")


def arguments_demo():
    section("2. POSITIONAL AND KEYWORD ARGUMENTS")
    print("Positional arguments:")
    introduce("Asha", 21, "Ahmedabad")

    print("\nKeyword arguments (order can vary):")
    introduce(city="Ahmedabad", name="Asha", age=21)

    print("\nMixed arguments:")
    introduce("Ravi", age=22, city="Surat")


# 3. *args

def calculate_total(*numbers):
    print("Received:", numbers)
    print("Type:", type(numbers).__name__)
    return sum(numbers)


def args_demo():
    section("3. *args - VARIABLE POSITIONAL ARGUMENTS")
    print("Total of two values:", calculate_total(10, 20))
    print("Total of four values:", calculate_total(10, 20, 30, 40))


# 4. **kwargs

def display_profile(**details):
    print("Received:", details)
    print("Type:", type(details).__name__)
    for key, value in details.items():
        print(f"{key}: {value}")


def kwargs_demo():
    section("4. **kwargs - VARIABLE KEYWORD ARGUMENTS")
    display_profile(name="Asha", role="Developer", city="Ahmedabad")


# 5. DEFAULT PARAMETERS

def send_message(name, message="Welcome"):
    return f"{message}, {name}!"


def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


def defaults_demo():
    section("5. DEFAULT PARAMETERS")
    print("Default value:", send_message("Asha"))
    print("Custom value:", send_message("Asha", "Good morning"))

    print("\nSafe mutable-default pattern:")
    print("First independent call:", add_item("Python"))
    print("Second independent call:", add_item("Django"))


# 6. LAMBDA FUNCTIONS

def lambda_demo():
    section("6. LAMBDA FUNCTIONS")
    square = lambda number: number ** 2
    print("Square of 5:", square(5))

    students = [
        {"name": "Asha", "score": 85},
        {"name": "Ravi", "score": 92},
        {"name": "Neha", "score": 78},
    ]
    students.sort(key=lambda student: student["score"])

    print("\nStudents sorted by score:")
    for student in students:
        print(student)


# 7. SCOPE: LOCAL, GLOBAL, AND NONLOCAL

global_count = 0


def increment_global():
    global global_count
    global_count += 1


def make_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


def scope_demo():
    section("7. SCOPE - LOCAL, GLOBAL, AND NONLOCAL")
    local_message = "I am local to scope_demo()."
    print("Local variable:", local_message)

    print("\nGlobal before:", global_count)
    increment_global()
    print("Global after:", global_count)

    counter = make_counter()
    print("\nNonlocal counter:")
    print("Call 1:", counter())
    print("Call 2:", counter())
    print("Call 3:", counter())


# 8. EXCEPTION HANDLING: TRY, EXCEPT, ELSE, FINALLY

def divide(first, second):
    try:
        result = first / second
    except ZeroDivisionError:
        print("Error: cannot divide by zero.")
    else:
        print("Division succeeded. Result:", result)
    finally:
        print("Division operation finished.")


def exception_handling_demo():
    section("8. EXCEPTION HANDLING")
    print("Successful operation:")
    divide(20, 4)

    print("\nOperation that raises ZeroDivisionError:")
    divide(20, 0)

    print("\nHandling ValueError:")
    try:
        int("not-a-number")
    except ValueError as error:
        print("Conversion failed:", error)


# 9. RAISING EXCEPTIONS

def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Withdrawal amount must be positive.")
    if amount > balance:
        raise ValueError("Insufficient balance.")
    return balance - amount


def raising_demo():
    section("9. RAISING EXCEPTIONS")
    print("Valid withdrawal:")
    try:
        print("Remaining balance:", withdraw(1000, 300))
    except ValueError as error:
        print("Withdrawal failed:", error)

    print("\nInvalid withdrawal:")
    try:
        withdraw(1000, 1500)
    except ValueError as error:
        print("Withdrawal failed:", error)


# 10. CUSTOM EXCEPTION CLASSES

class InsufficientFundsError(Exception):
    """Raised when a withdrawal exceeds the available balance."""


def withdraw_with_custom_error(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(
            f"Requested {amount}, but available balance is {balance}."
        )
    return balance - amount


def custom_exception_demo():
    section("10. CUSTOM EXCEPTION CLASSES")
    try:
        print("Remaining balance:", withdraw_with_custom_error(500, 800))
    except InsufficientFundsError as error:
        print("Custom exception caught:", error)


# MAIN: run each demonstration in sequence

if __name__ == "__main__":
    declarations_demo()
    arguments_demo()
    args_demo()
    kwargs_demo()
    defaults_demo()
    lambda_demo()
    scope_demo()
    exception_handling_demo()
    raising_demo()
    custom_exception_demo()

    section("ALL DEMONSTRATIONS COMPLETED")
