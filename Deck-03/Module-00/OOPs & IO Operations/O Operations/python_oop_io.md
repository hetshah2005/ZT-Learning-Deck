# Python OOP and File I/O

## 1. Object-Oriented Programming (OOP)

OOP organizes code around **objects** that combine data (attributes) and behavior (methods). It helps model real-world concepts, keep related logic together, and reuse behavior.

### 1.1 Classes

A **class** is a blueprint for creating objects. It defines the attributes and methods its instances can have.

```python
class Student:
    def introduce(self):
        print("I am a student")
```

### 1.2 Objects

An **object** is a concrete instance of a class. Each instance has its own instance state.

```python
student1 = Student()
student2 = Student()

student1.name = "Asha"
student2.name = "Ravi"
```

`student1` and `student2` are separate objects. Their instance attributes can hold different values.

### 1.3 `__init__` constructor

`__init__` is automatically called after a new instance is created. It initializes the object's state. Strictly speaking, `__new__` creates the instance; `__init__` initializes it.

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student = Student("Asha", 20)
```

- `self` refers to the current instance.
- `self.name` and `self.age` are instance attributes.

### 1.4 Instance methods, class methods, and static methods

| Method type | First parameter | Intended use |
|---|---|---|
| Instance method | `self` | Read or modify one object's state |
| Class method | `cls` | Work with class-level state or provide alternate constructors |
| Static method | None automatically | Utility logic related to the class |

```python
class Employee:
    company = "Acme"

    def __init__(self, name):
        self.name = name

    def describe(self):              # instance method
        return f"{self.name} works at {self.company}"

    @classmethod
    def change_company(cls, name):   # class method
        cls.company = name

    @staticmethod
    def is_valid_name(name):         # static method
        return isinstance(name, str) and bool(name.strip())
```

### 1.5 Inheritance

**Inheritance** lets a child class reuse and specialize attributes and methods from a parent class.

```python
class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")
```

`Dog` inherits `eat()` from `Animal` and adds `bark()`.

### 1.6 Method overriding and `super()`

**Method overriding** happens when a subclass defines a method with the same name as an inherited method. The subclass implementation is used for calls on that subclass.

```python
class Animal:
    def speak(self):
        print("Some sound")

class Dog(Animal):
    def speak(self):
        super().speak()
        print("Woof")
```

`super()` provides access to the next implementation in the method resolution order (MRO). It is commonly used to extend parent behavior rather than duplicate it.

### 1.7 Encapsulation

**Encapsulation** keeps data and the methods that operate on it together, while providing a controlled interface.

Python does not enforce traditional private access modifiers:
- `name` is public by convention.
- `_name` signals internal/protected use by convention.
- `__name` triggers name mangling; it is not absolute privacy.

A `property` can validate values while keeping attribute-style access:

```python
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value
```

### 1.8 Polymorphism

**Polymorphism** means different object types can respond to the same operation in their own way. Python commonly uses duck typing: code cares about the supported behavior, not necessarily the object's inheritance tree.

```python
class EmailNotification:
    def send(self):
        print("Sending email")

class SMSNotification:
    def send(self):
        print("Sending SMS")

def notify(notification):
    notification.send()
```

Both objects work with `notify()` because both provide `send()`.

### 1.9 Abstract base classes

An **abstract base class (ABC)** defines an interface that subclasses are expected to implement. A class with unimplemented abstract methods cannot be instantiated.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
```

Use ABCs when you want to enforce a shared contract across related implementations.

---

## 2. File and Database Connectivity

### 2.1 Reading and writing files with `open()`

`open()` opens a file and returns a file object. Common modes:

| Mode | Meaning |
|---|---|
| `"r"` | Read; file must exist |
| `"w"` | Write; creates or truncates the file |
| `"a"` | Append; creates if missing |
| `"x"` | Create; fails if the file already exists |
| `"b"` | Binary mode modifier, e.g. `"rb"` |
| `"t"` | Text mode modifier; default, e.g. `"rt"` |
| `"+"` | Reading and writing, e.g. `"r+"` |

Prefer `with` because it closes the file even if an exception occurs.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("First line\n")

with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

Useful reading methods:
- `read()` reads all remaining content (or a specified number of characters/bytes).
- `readline()` reads one line.
- `readlines()` returns remaining lines as a list.
- Iterating over the file reads it line by line and is usually memory-efficient for large files.

`write()` writes a string; it does not automatically add a newline. Use `"\n"` when needed.

### 2.2 JSON file parsing

JSON is a text format commonly used to exchange structured data. Python's built-in `json` module converts between JSON and Python values.

| Python | JSON |
|---|---|
| `dict` | object |
| `list` | array |
| `str` | string |
| `int` / `float` | number |
| `True` / `False` | `true` / `false` |
| `None` | `null` |

- `json.load(file)` parses JSON from an open file object.
- `json.dump(data, file)` serializes Python data into an open file object.
- `json.loads(text)` parses a JSON string.
- `json.dumps(data)` serializes Python data into a JSON string.

```python
import json

student = {"id": 1, "name": "Asha", "active": True}

with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

with open("student.json", "r", encoding="utf-8") as file:
    loaded_student = json.load(file)
```

Handle malformed JSON with `json.JSONDecodeError`, and file access problems with exceptions such as `FileNotFoundError` and `PermissionError`.

### 2.3 Raw SQL connectivity using database drivers

A database driver lets Python connect directly to a database and execute SQL. This is **raw SQL connectivity**: there is no ORM translating model operations into SQL for you.

Common drivers:
- MySQL: `mysql-connector-python` or `PyMySQL`
- PostgreSQL: `psycopg2` (or its maintained binary distribution for suitable development environments)

Typical flow:

1. Install the driver.
2. Read credentials from environment variables or a secret manager; do not hardcode passwords.
3. Open a database connection.
4. Create a cursor.
5. Execute SQL using parameters.
6. Fetch rows for queries.
7. Commit successful writes; roll back failed transactions when appropriate.
8. Close the cursor and connection (or use context managers supported by the driver).

**Parameterized queries are essential.** Do not build SQL by concatenating user input. Parameters keep values separate from SQL syntax and help prevent SQL injection.

Generic DB-API style example (exact connection options and context-manager behavior vary by driver):

```python
cursor.execute(
    "SELECT id, name FROM students WHERE id = %s",
    (student_id,)
)
rows = cursor.fetchall()
```

For a write:

```python
cursor.execute(
    "INSERT INTO students (name, age) VALUES (%s, %s)",
    (name, age)
)
connection.commit()
```

Placeholder syntax is driver-specific. `%s` is used by MySQL Connector/PyMySQL and psycopg2 for values; SQLite, for example, uses `?`. Never assume placeholder syntax is interchangeable across drivers.

#### MySQL example with `mysql-connector-python`

```python
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="app_user",
    password="read-from-environment",
    database="school"
)

try:
    cursor = connection.cursor()
    cursor.execute(
        "SELECT id, name FROM students WHERE id = %s",
        (1,)
    )
    print(cursor.fetchall())
finally:
    cursor.close()
    connection.close()
```

#### PostgreSQL example with `psycopg2`

```python
import psycopg2

connection = psycopg2.connect(
    host="localhost",
    dbname="school",
    user="app_user",
    password="read-from-environment"
)

try:
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT id, name FROM students WHERE id = %s",
            (1,)
        )
        print(cursor.fetchall())
    connection.commit()
finally:
    connection.close()
```

These examples require a running database, an existing database/schema, valid credentials, and the relevant driver package. The code file below keeps live database calls optional so it can be run without installing drivers or connecting to a database.

### 2.4 Raw SQL vs ORM

| Raw SQL + driver | ORM |
|---|---|
| You write SQL directly | You work with models/objects and ORM query APIs |
| Fine-grained control over SQL | Often faster to develop and maintain |
| You manage mapping rows to application data | ORM maps rows to objects |
| SQL and schema details are more visible | Some SQL details are abstracted |

Raw SQL is useful for learning SQL, specialized queries, performance-sensitive operations, or working with an existing database. An ORM is often useful for routine application CRUD and relationship management. Neither removes the need to understand SQL, transactions, indexes, and database design.
