# 01 Variable declaration & scope

name = "Zignuts"        # no keyword, no sigil
count = 10
MAX_USERS = 100         # convention only - not enforced immutable

def greet():
    local = "hi"
    print(local)         # function-scoped (LEGB: Local, Enclosing, Global, Built-in)
    global count          # explicit opt-in to modify the module-level name
    count += 1
    print(count)

print(name)
print(count)
print(MAX_USERS)
greet()

# 02 Data types & type coercion

i = 42                    # int (arbitrary precision)
f = 3.14                   # float
s = "text"                  # str
b = True                    # bool
n = None                    # NoneType
a = [1, 2, 3]                # list

# "5" + 3                      # TypeError: can only concatenate str
print("5" + str(3))                  # "53" - must convert explicitly
# int("12abc")                   # ValueError - all-or-nothing parsing
print(float("3.14"))                   # 3.14 - explicit conversion required


#  03 String handling
name = "Zignuts"
greeting = "Hello, " + name + "!"        # + concatenation
greeting2 = f"Hello, {name}!"              # f-string interpolation (3.6+)
multiline = f"Multi-line for {name}\n...continues"  # triple-quoted f-strings also work

print(name)
print(greeting)
print(greeting2)
print(multiline)
print(name.upper())               # "ZIGNUTS"
print(len(name))                     # 7
print("gn" in name)         # True
print("  hi  ".strip())          # "hi"
print(", ".join(["a", "b"]))            # "a, b" Joins elements of an array into a single string

# 04 Functions

def add(a: int, b: int = 0) -> int:
    return a + b
print(add(5))

def total(*nums: int) -> int:          # *args variadic, types are advisory not compoulsory to pass int everytime
    return sum(nums)
print(total(3, 5, 6, 2, 1))

def named(**kwargs):                    # **kwargs for arbitrary keyword args
    return kwargs
print(named(name="Het", greeting="Hello"))

double = lambda x: x * 2                 # anonymous function (single expression only)
print(double(8))

factor = 3
scaled = lambda x: x * factor              # closures capture automatically by reference to name
print(scaled(6))

# 05 Loops

for i in range(3):
    print(i)

i = 0
while i < 3:
    i += 1

items = ["a", "b", "c"]
for item in items:
    print(item)
for index, item in enumerate(items):
    print(index, item)

# Generators - lazy iteration : yield keyword turns a function into a generator, allowing it to pause execution, return a single value, and resume from that exact point when the next value is requested

def count_to_three():
    print("Starting...")
    yield 1
    print("Resuming...")
    yield 2
    print("Almost done...")
    yield 3


# 1. Calling the function returns a generator object (code doesn't run yet)
numbers = count_to_three()

# 2. Iterating over it runs the code step-by-step
for num in numbers:
    print(f"Got: {num}\n")

# 06 Conditionals & pattern matching
role = "admin"
if role == "admin":
    print("full access")
elif role == "editor":
    print("limited access")
else:
    print("read only")

status = "banned"
match status:                        # Python 3.10+ structural pattern matching
    case "active" | "trial":
        label = "live"
    case "banned":
        label = "blocked"
    case _:
        label = "unknown"
print(label)

# 07 Arrays/lists & objects/dicts
lst = [1, 2, 3]                        # list
lst.append(4) 
print(lst)                           # push
[x * 2 for x in lst] 
print(lst)                      # list comprehension - idiomatic map
[x for x in lst if x % 2 == 0]               # list comprehension - idiomatic filter
print(lst)  
d = {"name": "Zignuts", "role": "TPM"}         # dict - a DIFFERENT type from list
d["team"] = 25
for key, value in d.items():
    print(f"{key} : {value}")

# 08 Classes & OOP basics
class User:
    def __init__(self, name: str, email: str, age: int = 18):
        self.name = name              # public by convention
        self._email = email             # single underscore = "internal use"
        self.__age = age                  # double underscore = name-mangled ("private-ish")

    def greet(self) -> str:               # `self` is explicit, always first param
        return f"Hi, {self.name}. Your email is {self._email}. Your age is {self.__age}"

    def _audit_log(self):                   # leading underscore signals "don't touch"
        pass

u = User("Zignuts", "d@zignuts.com")
print(u.greet())


# 09 Inheritance, interfaces, traits & mixins

from abc import ABC, abstractmethod

class Notifiable(ABC):                  # abstract base class acts as the "interface"
    @abstractmethod
    def notify(self, msg: str) -> None: ...

class Loggable:                           # a plain class used as a mixin
    def log(self, msg: str) -> None:
        print(f"[LOG] {msg}")

class Employee(
    # Person, 
    Notifiable, 
    Loggable):   # MULTIPLE inheritance, natively
    def notify(self, msg: str) -> None:
        self.log(msg)
        # super().notify(msg) walks the Method Resolution Order (MRO)

e = Employee()
e.notify("Hello")

# 10 Error Handling 
class InsufficientFundsError(Exception):
    pass

def withdraw(amount: float, balance: float) -> float:
    if amount > balance:
        raise InsufficientFundsError("Not enough balance")
    return balance - amount

try:
    withdraw(500, 100)
except InsufficientFundsError as e:
    print(f"Failed: {e}")
except Exception as e:                  # broad catch-all
    print(f"Unexpected: {e}")
else:
    print("Runs only if no exception was raised")
finally:
    print("Cleanup runs regardless")

# 11 Asynchronous & Concurrency Model

import asyncio
import aiohttp # type: ignore

async def fetch_user(session, user_id: int) -> dict:
    async with session.get(
        f"https://dummyjson.com/products/{user_id}"
    ) as resp:
        return await resp.json()

async def main():
    async with aiohttp.ClientSession() as session:
        users = await asyncio.gather( # This is where concurrency happens.
                                        # - Creates three coroutine objects.
                                        # - asyncio.gather() schedules them to run concurrently.
                                        # - The event loop coordinates their execution.
                                        # - It returns results after all three complete. 
            *[fetch_user(session, i) for i in range(1, 4)]
        )

    print(users)

asyncio.run(main())

# Practical Building Blocks : 01 File Handling

from pathlib import Path

sourcepath = Path(__file__).parent.parent / "data.txt"
destpath = Path(__file__).parent.parent / "out.txt"
# Read the whole file at once
contents = Path(sourcepath).read_text()
print(contents)

# Write (overwrite) / append
Path(destpath).write_text("hello\n")
with open(destpath, "a") as f:
    f.write("more")

contents = Path(destpath).read_text()
print(contents)

# Exists / delete
p = Path(destpath)
if p.exists():
    p.unlink()

# Line-by-line (memory-efficient - file object is itself an iterator)
with open(sourcepath) as f:
    for line in f:
        print(line, end="")


# Practical Building Blocks : 02 Running Shell Commands
import subprocess

# Preferred modern API - no shell by default (safer)
result = subprocess.run(
    ["ls", "-la"],            # list of args, NOT a single string - avoids shell injection
    capture_output=True, text=True, check=True,
)
print(result.stdout, result.returncode)

# NEVER pass untrusted input with shell=True:
filename =  "../data.txt"
subprocess.run(["cat", filename])   # args list keeps this safe

# Practical Building Blocks : 03 JSON Handling and Parsing

import json
data = {"name": "Zignuts", "role": "TPM", "team": 25}
payload = json.dumps(data, indent=2)
try:
    decoded = json.loads(payload)
    print()
    print(decoded)
except json.JSONDecodeError as e:
    raise RuntimeError(str(e))

# For validated, typed parsing (recommended for external input):
from pydantic import BaseModel
class User(BaseModel):
    name: str
    role: str
    team: int

user = User.model_validate_json(payload)   # raises a clear error on bad shape/types
print("User Model Data : ",user)

# Practical Building Blocks : 04 Common String Function

s = "  hello world  "
old = "world"
new = "Python"
needle = "hello"
prefix = "hello"
suffix = "world"
n = 42
arr = ["PHP", "Python", "JavaScript"]
print(f"Original: [{s}]")
# 1. Length
print("Length:", len(s))
# 2. Uppercase / lowercase
print("Uppercase:", s.upper())
print("Lowercase:", s.lower())
# 3. Trim whitespace
print("Trim:", f"[{s.strip()}]")
# 4. Substring
print("Substring:", s[0:5])
# 5. Replace
print("Replace:", s.replace(old, new))
# 6. Split
print("Split:", s.split())
# 7. Join
print("Join:", ", ".join(arr))
# 8. Contains
print("Contains:", needle in s)
# 9. Starts with / ends with
print("Starts with:", s.strip().startswith(prefix))
print("Ends with:", s.strip().endswith(suffix))
# 10. Index of
print("Index:", s.find(needle))
# 11. Pad
print("Pad:", f"[{'Python'.ljust(10)}]")
# 12. Repeat
print("Repeat:", "Python " * 3)
# 13. Format
print("Formatted:", f"{n:05d}")

# Practical Building Blocks : 04 Common Array Function

from itertools import chain

a = [1, 2, 3, 4, 5, -2]
b = [6, 7, 8]

print("Original:", a)

# 1. Map
print("Map:", [x * 2 for x in a])
# 2. Filter
print("Filter:", [x for x in a if x > 0])
# 3. Reduce
print("Reduce (Sum):", sum(a))
# 4. Sort (creates a new sorted list)
print("Sort:", sorted(a))
# 5. Reverse
print("Reverse:", list(reversed(a)))
# 6. Merge
print("Merge:", a + b)
# 7. Unique
print("Unique:", list(dict.fromkeys([1, 2, 2, 3, 3, 4])))
# 8. Find first match
found = next((x for x in a if x > 2), None)
print("Find:", found)
# 9. Contains
print("Contains 3:", 3 in a)
# 10. Length
print("Length:", len(a))
# 11. Slice
print("Slice:", a[0:3])
# 12. Flatten one level
nested = [[1, 2], [3, 4], [5, 6]]
print("Flatten:", list(chain.from_iterable(nested)))
