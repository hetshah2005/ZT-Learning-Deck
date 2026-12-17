"""
PYTHON BASICS — RUNNABLE EXAMPLES

Run with:
    python python_fundamentals.py

Set RUN_INTERACTIVE = False near the bottom to skip input prompts.
The setup commands are documented in comments because they belong in
the terminal, not inside a Python program.
"""

# ============================================================
# 0. ENVIRONMENT SETUP — TERMINAL COMMANDS
# ============================================================

# Create venv:
#   python3 -m venv .venv
#
# Activate on macOS/Linux:
#   source .venv/bin/activate
#
# Activate on Windows PowerShell:
#   .venv\Scripts\Activate.ps1
#
# Install/list/remove packages:
#   python -m pip install requests
#   python -m pip list
#   python -m pip show requests
#   python -m pip uninstall requests
#
# Save and restore dependencies:
#   python -m pip freeze > requirements.txt
#   python -m pip install -r requirements.txt
#
# Deactivate:
#   deactivate
#
# Poetry: Dependency Manager
#   poetry init
#   poetry add requests
#   poetry install
#   poetry run python python_fundamentals.py


def heading(title):
    print("\n" + "=" * 64)
    print(title)
    print("=" * 64)


# ============================================================
# 1. VARIABLES AND ASSIGNMENT
# ============================================================

def variables_demo():
    heading("1. VARIABLES AND ASSIGNMENT")

    age = 21
    name = "Alex"
    price = 19.99
    active = True
    result = None

    print(age, name, price, active, result)

    # Reassignment: the name can refer to another type of object.
    value = 10
    print(value, type(value))
    value = "ten"
    print(value, type(value))

    # Multiple assignment and unpacking.
    first, second = 10, 20
    x = y = 0
    print("Multiple:", first, second)
    print("Chained:", x, y)

    # Swap values.
    first, second = second, first
    print("Swapped:", first, second)

    # Annotation communicates intent; it is not runtime enforcement.
    score: int = 95
    print("Annotated score:", score)

    # Naming convention examples.
    student_name = "Alex"
    total_marks = 450
    print(student_name, total_marks)


# ============================================================
# 2. DATA TYPES AND OPERATIONS
# ============================================================

def data_types_demo():
    heading("2. DATA TYPES")

    # Fundamental types.
    samples = [42, 3.14, "Python", True, None]
    for item in samples:
        print(repr(item), type(item), isinstance(item, object)) # repr for developer friendly string representation of item

    print("isinstance(42, int):", isinstance(42, int))
    print("isinstance(True, int):", isinstance(True, int))  # True

    # Numeric operations.
    a, b = 10, 3
    print("\nNumeric operators:")
    print("addition:", a + b)
    print("subtraction:", a - b)
    print("multiplication:", a * b)
    print("division:", a / b)
    print("floor division:", a // b)
    print("modulo:", a % b)
    print("power:", a ** b)
    print("unary minus:", -a)
    print("abs:", abs(-a))
    print("round:", round(3.14159, 2))

    # Strings: indexing, slicing, methods, membership and operators.
    text = "  Python Programming  "
    print("\nString:", repr(text))
    print("length:", len(text))
    print("index 0:", text[0])
    print("index -1:", text[-1])
    print("slice:", text[2:8])
    print("step slice:", text[::2])
    print("reverse:", text[::-1])
    print("lower:", text.lower())
    print("upper:", text.upper())
    print("title:", text.title())
    print("strip:", text.strip())
    print("replace:", text.replace("Python", "Java"))
    print("split:", "a,b,c".split(","))
    print("join:", "-".join(["a", "b", "c"]))
    print("startswith:", text.startswith("  "))
    print("membership:", "Program" in text)
    print("concatenation:", "Hello " + "Python")
    print("repetition:", "ha" * 3)
    # Strings are immutable: text[0] = "p" raises TypeError.

    # Lists: ordered and mutable.
    values = [10, 20, 30]
    print("\nList:", values)
    values.append(40)
    values.extend([50, 60])
    values.insert(1, 15)
    print("append/extend/insert:", values)
    values.remove(30)
    print("remove:", values)
    popped = values.pop()
    print("pop:", popped, values)
    values[0] = 99
    print("update index:", values)
    print("slice:", values[1:3])
    print("contains 20:", 20 in values)
    values.sort()
    print("sort:", values)
    values.reverse()
    print("reverse:", values)
    copied = values.copy()
    print("copy:", copied)
    values.clear()
    print("clear:", values)

    # Tuples: ordered and immutable.
    point = (10, 20, 10)
    print("\nTuple:", point)
    print("index:", point[0])
    print("count:", point.count(10))
    print("index method:", point.index(20))
    x_coord, y_coord, extra = point
    print("unpacked:", x_coord, y_coord, extra)
    # point[0] = 99 raises TypeError.

    # Sets: unique values and set algebra.
    unique = {1, 2, 2, 3}
    print("\nSet removes duplicates:", unique)
    unique.add(4)
    unique.update([4, 5, 6])
    unique.discard(99)  # Safe if item does not exist.
    print("add/update/discard:", unique)
    left, right = {1, 2, 3}, {3, 4, 5}
    print("union:", left | right)
    print("intersection:", left & right)
    print("difference:", left - right)
    print("symmetric difference:", left ^ right)
    print("subset:", {1, 2}.issubset(left))

    # Dictionaries: key-value mappings.
    student = {"name": "Alex", "age": 21}
    print("\nDictionary:", student)
    print("index by key:", student["name"])
    print("get with default:", student.get("grade", "Not assigned"))
    student["age"] = 22
    student["grade"] = "A"
    print("after update/add:", student)
    print("keys:", list(student.keys()))
    print("values:", list(student.values()))
    print("items:", list(student.items()))
    print("key membership:", "name" in student)
    removed = student.pop("grade")
    print("pop:", removed, student)
    for key, val in student.items():
        print(key, "=>", val)


# ============================================================
# 3. TYPE CASTING
# ============================================================

def casting_demo():
    heading("3. TYPE CASTING")

    print("int:", int("25"))
    print("float:", float("3.14"))
    print("str:", str(25))
    print("bool:", bool(1))
    print("list:", list("cat"))
    print("tuple:", tuple([1, 2]))
    print("set:", set([1, 1, 2]))
    print("dict:", dict([("name", "Alex"), ("age", 21)]))

    # int(float) truncates fractional digits; it does not round.
    print("int(3.9):", int(3.9))
    print("round(3.9):", round(3.9))
    print('int(float("3.5")):', int(float("3.5")))

    falsy = [False, None, 0, 0.0, "", [], {}, set()]
    truthy = [True, 1, -1, "0", "hello", [0], {"x": 0}]

    print("\nFalsy values:")
    for item in falsy:
        print(repr(item), "=>", bool(item))

    print("\nTruthy values:")
    for item in truthy:
        print(repr(item), "=>", bool(item))

    # Conversion errors.
    for raw in ["123", "3.5", "hello"]:
        try:
            print("int conversion:", raw, "=>", int(raw))
        except ValueError as error:
            print("Conversion failed:", raw, error)


# ============================================================
# 4. OUTPUT
# ============================================================

def output_demo():
    heading("4. OUTPUT WITH print()")

    print("Simple output")
    print("Multiple", "values", 123)
    print("Custom separator", "red", "green", "blue", sep=" | ")
    print("Custom ending", end=" ")
    print("continues on same line")
    name, age = "Alex", 21
    print(f"f-string: {name} is {age}")
    print(f"Formatted decimal: {3.14159:.2f}")


# ============================================================
# 5. INPUT
# ============================================================

def input_demo():
    heading("5. INPUT WITH input()")

    name = input("Enter your name: ")
    raw_age = input("Enter your age: ")
    print("input returns:", repr(raw_age), type(raw_age))

    try:
        age = int(raw_age)
    except ValueError:
        print("Age must be a whole number.")
    else:
        print(f"Hello {name}; next year you will be {age + 1}.")


# ============================================================
# 6. CONDITIONALS AND OPERATORS
# ============================================================

def conditions_demo():
    heading("6. CONDITIONALS")

    marks = 82
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 40:
        grade = "D"
    else:
        grade = "F"
    print("Grade:", grade)

    a, b = 10, 5
    print("\nComparisons:")
    print(a == b, a != b, a > b, a < b, a >= b, a <= b)

    age, has_id, blocked = 20, True, False
    print("\nLogical:")
    print(age >= 18 and has_id)
    print(age >= 18 or has_id)
    print(not blocked)

    # Short-circuit: the right side is not evaluated when unnecessary.
    username = ""
    print("Short-circuit and:", bool(username) and username[0] == "A")
    print("Short-circuit or:", bool(username) or "Guest")

    languages = ["Python", "Java"]
    print("\nMembership:")
    print("Python" in languages)
    print("Go" not in languages)

    result = None
    print("\nIdentity:")
    print(result is None)
    print(result is not None)

    if username:
        print("Username supplied")
    else:
        print("Username is empty")


# ============================================================
# 7. FOR LOOPS
# ============================================================

def for_loops_demo():
    heading("7. FOR LOOPS")

    languages = ["Python", "JavaScript", "Java"]
    for language in languages:
        print("Item:", language)

    print("\nrange(stop):")
    for n in range(5):
        print(n)

    print("\nrange(start, stop):")
    for n in range(1, 5):
        print(n)

    print("\nrange(start, stop, step):")
    for n in range(1, 10, 2):
        print(n)

    print("\nNegative step:")
    for n in range(5, 0, -1):
        print(n)

    print("\nenumerate:")
    for index, language in enumerate(languages, start=1):
        print(index, language)

    print("\nString iteration:")
    for character in "Python":
        print(character)

    print("\nDictionary iteration:")
    student = {"name": "Alex", "age": 21}
    for key in student:
        print("key:", key)
    for key, value in student.items():
        print(key, value)

    print("\nNested loops:")
    for row in range(1, 3):
        for column in range(1, 3):
            print(row, column)


# ============================================================
# 8. WHILE LOOPS
# ============================================================

def while_loops_demo():
    heading("8. WHILE LOOPS")

    count = 1
    while count <= 5:
        print(count)
        count += 1

    remaining = 3
    while remaining > 0:
        print("Remaining:", remaining)
        remaining -= 1
    print("Finished")


# ============================================================
# 9. LOOP CONTROL
# ============================================================

def loop_control_demo():
    heading("9. BREAK, CONTINUE, PASS, AND LOOP ELSE")

    print("break at 4:")
    for number in range(1, 7):
        if number == 4:
            break
        print(number)

    print("\ncontinue skips 3:")
    for number in range(1, 6):
        if number == 3:
            continue
        print(number)

    print("\npass is a no-op:")
    for number in range(1, 4):
        if number == 2:
            pass
        print(number)

    print("\nLoop else runs after normal completion:")
    for number in range(3):
        print(number)
    else:
        print("Completed without break")

    print("\nLoop else does not run after break:")
    for number in range(3):
        if number == 1:
            break
    else:
        print("This line does not execute")

    print("\nSearch pattern using break and loop else:")
    target = 7
    values = [2, 4, 6, 8]
    for value in values:
        if value == target:
            print("Found", target)
            break
    else:
        print("Target not found:", target)


# ============================================================
# 10. INTEGRATED MINI PROGRAM
# ============================================================

def student_grade_program():
    heading("10. STUDENT GRADE PROGRAM")

    name = input("Student name: ")
    try:
        marks = float(input("Marks (0-100): "))
    except ValueError:
        print("Enter numeric marks.")
        return

    if not 0 <= marks <= 100:
        print("Marks must be between 0 and 100.")
        return

    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 40:
        grade = "D"
    else:
        grade = "F"

    status = "Pass" if marks >= 40 else "Fail"

    print("\nStudent report")
    print("Name:", name)
    print(f"Marks: {marks:.2f}")
    print("Grade:", grade)
    print("Status:", status)

    subjects = ["Python", "Django", "SQL"]
    print("\nSubjects:")
    for index, subject in enumerate(subjects, start=1):
        print(f"{index}. {subject}")


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    RUN_INTERACTIVE = True

    variables_demo()
    data_types_demo()
    casting_demo()
    output_demo()
    conditions_demo()
    for_loops_demo()
    while_loops_demo()
    loop_control_demo()

    if RUN_INTERACTIVE:
        input_demo()
        student_grade_program()
