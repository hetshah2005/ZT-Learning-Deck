"""
Python OOP and File I/O examples.

The file and JSON examples create a small `oop_io_demo_data` directory
in the current working directory.

Database examples are optional: install the relevant driver, configure
environment variables, and call the function for a real database.
"""

from abc import ABC, abstractmethod
import json
import os
from pathlib import Path


# ============================================================
# 1. CLASSES, OBJECTS, AND __init__
# ============================================================

class Student:
    """A simple class representing a student."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old.")


student_one = Student("Het", 21)
student_two = Student("Preet", 21)

print("\n=== CLASSES, OBJECTS, AND __init__ ===")
student_one.introduce()
student_two.introduce()


# ============================================================
# 2. INSTANCE, CLASS, AND STATIC METHODS
# ============================================================

class Employee:
    company = "Zignuts"

    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"{self.name} works at {self.company}"

    @classmethod
    def change_company(cls, company_name):
        cls.company = company_name

    @staticmethod
    def is_valid_name(name):
        return isinstance(name, str) and bool(name.strip())


print("\n=== INSTANCE, CLASS, AND STATIC METHODS ===")
employee = Employee("Het")
print(employee.describe())
Employee.change_company("ZT")
print(employee.describe())
print("Valid name:", Employee.is_valid_name("Het"))
print("Invalid name:", Employee.is_valid_name("   "))


# ============================================================
# 3. INHERITANCE, OVERRIDING, AND super()
# ============================================================

class Animal:
    def speak(self):
        print("The animal makes a sound.")


class Dog(Animal):
    def speak(self):
        super().speak()
        print("The dog barks.")


print("\n=== INHERITANCE, OVERRIDING, AND super() ===")
dog = Dog()
dog.speak()


# ============================================================
# 4. ENCAPSULATION AND PROPERTY
# ============================================================

class BankAccount:
    def __init__(self, opening_balance):
        self.balance = opening_balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = amount

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.balance += amount


print("\n=== ENCAPSULATION AND PROPERTY ===")
account = BankAccount(100)
account.deposit(50)
print("Account balance:", account.balance)

try:
    account.balance = -10
except ValueError as error:
    print("Validation error:", error)


# ============================================================
# 5. POLYMORPHISM
# ============================================================

class EmailNotification:
    def send(self):
        print("Sending an email notification.")


class SMSNotification:
    def send(self):
        print("Sending an SMS notification.")


def notify(notification):
    notification.send()


print("\n=== POLYMORPHISM ===")
notify(EmailNotification())
notify(SMSNotification())


# ============================================================
# 6. ABSTRACT BASE CLASSES
# ============================================================

class Shape(ABC):
    @abstractmethod
    def area(self):
        """Return the area of the shape."""
        raise NotImplementedError


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


print("\n=== ABSTRACT BASE CLASSES ===")
rectangle = Rectangle(5, 3)
print("Rectangle area:", rectangle.area())


# ============================================================
# 7. FILE READING AND WRITING
# ============================================================

DEMO_DIR = Path("oop_io_demo_data")
DEMO_DIR.mkdir(exist_ok=True)
TEXT_FILE = DEMO_DIR / "notes.txt"

print("\n=== FILE READING AND WRITING ===")

# "w" creates the file or truncates an existing file.
with open(TEXT_FILE, "w", encoding="utf-8") as file:
    file.write("First line\n")
    file.write("Second line\n")

# "a" appends without replacing existing content.
with open(TEXT_FILE, "a", encoding="utf-8") as file:
    file.write("Third line\n")

# read() reads all remaining content.
with open(TEXT_FILE, "r", encoding="utf-8") as file:
    print("read():")
    print(file.read(), end="")

# readline() reads one line.
with open(TEXT_FILE, "r", encoding="utf-8") as file:
    print("\nreadline():")
    print(file.readline().rstrip())

# readlines() returns a list of remaining lines.
with open(TEXT_FILE, "r", encoding="utf-8") as file:
    print("\nreadlines():")
    print(file.readlines())

# Iteration is suitable for processing a file line by line.
with open(TEXT_FILE, "r", encoding="utf-8") as file:
    print("Line-by-line iteration:")
    for line_number, line in enumerate(file, start=1):
        print(f"{line_number}: {line.rstrip()}")

# "x" creates a new file and raises FileExistsError if it exists.
EXCLUSIVE_FILE = DEMO_DIR / "created_once.txt"
try:
    with open(EXCLUSIVE_FILE, "x", encoding="utf-8") as file:
        file.write("Created using x mode.\n")
    print("\nExclusive-create mode: file created.")
except FileExistsError:
    print("\nExclusive-create mode: file already exists.")

# Binary mode works with bytes rather than text.
BINARY_FILE = DEMO_DIR / "sample.bin"
with open(BINARY_FILE, "wb") as file:
    file.write(b"\x00\x01\x02")

with open(BINARY_FILE, "rb") as file:
    print("Binary file bytes:", file.read())


# ============================================================
# 8. FILE ERROR HANDLING
# ============================================================

print("\n=== FILE ERROR HANDLING ===")
missing_file = DEMO_DIR / "does_not_exist.txt"

try:
    with open(missing_file, "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("FileNotFoundError: the requested file does not exist.")
except PermissionError:
    print("PermissionError: the file cannot be accessed.")


# ============================================================
# 9. JSON SERIALIZATION AND PARSING
# ============================================================

JSON_FILE = DEMO_DIR / "student.json"

student_data = {
    "id": 101,
    "name": "Het",
    "age": 20,
    "active": True,
    "subjects": ["Python", "Database Systems"],
}

print("\n=== JSON SERIALIZATION AND PARSING ===")

# json.dump() writes Python data as JSON to a file.
with open(JSON_FILE, "w", encoding="utf-8") as file:
    json.dump(student_data, file, indent=4)

# json.load() parses JSON from a file into Python values.
with open(JSON_FILE, "r", encoding="utf-8") as file:
    loaded_student = json.load(file)

print("Loaded JSON data:", loaded_student)
print("Student name:", loaded_student["name"])

# dumps() and loads() work with JSON strings instead of files.
json_text = json.dumps(student_data)
parsed_data = json.loads(json_text)
print("JSON string round trip:", parsed_data["id"])

# Malformed JSON raises JSONDecodeError.
try:
    json.loads('{"name": "Het",}')
except json.JSONDecodeError as error:
    print("JSON parsing error:", error.msg)


# ============================================================
# 10. RAW SQL CONNECTIVITY - OPTIONAL MYSQL EXAMPLE
# ============================================================

def fetch_mysql_student(student_id):
    """
    Fetch one student using mysql-connector-python.

    Install: pip install mysql-connector-python
    Configure MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE.
    The database and students table must already exist.
    """
    import mysql.connector # type: ignore

    connection = mysql.connector.connect(
        host=os.environ["MYSQL_HOST"],
        user=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
        database=os.environ["MYSQL_DATABASE"],
    )
    cursor = None

    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT id, name FROM students WHERE id = %s",
            (student_id,),
        )
        return cursor.fetchone()
    finally:
        if cursor is not None:
            cursor.close()
        connection.close()


# ============================================================
# 11. RAW SQL CONNECTIVITY - OPTIONAL POSTGRESQL EXAMPLE
# ============================================================

def fetch_postgres_student(student_id):
    """
    Fetch one student using psycopg2.

    Install: pip install psycopg2-binary
    Configure PGHOST, PGDATABASE, PGUSER, PGPASSWORD.
    The database and students table must already exist.
    """
    import psycopg2 # type: ignore

    connection = psycopg2.connect(
        host=os.environ["PGHOST"],
        dbname=os.environ["PGDATABASE"],
        user=os.environ["PGUSER"],
        password=os.environ["PGPASSWORD"],
    )

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, name FROM students WHERE id = %s",
                (student_id,),
            )
            result = cursor.fetchone()
        connection.commit()
        return result
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


print("\n=== RAW SQL CONNECTIVITY ===")
print("Optional MySQL function: fetch_mysql_student(student_id)")
print("Optional PostgreSQL function: fetch_postgres_student(student_id)")
print("No database connection was attempted.")
print("\nDemo files created in:", DEMO_DIR.resolve())
