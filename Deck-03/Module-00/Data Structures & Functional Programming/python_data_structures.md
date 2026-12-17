# Python Collections --- Notes

Focused theory and snippets for lists, tuples, sets, dictionaries,
operations, and comprehensions. The separate `python_data_structures.py`
file contains runnable examples.

## 1. Lists

A **list** is an ordered, mutable collection. It allows duplicates and
can contain different types.

``` python
numbers = [10, 20, 30, 20]
mixed = ["Alex", 21, True]
empty = []
```

### Indexing and slicing

Indexes start at zero; negative indexes count from the end. Invalid
indexes raise `IndexError`.

``` python
items = ["Python", "Java", "C++", "Go"]
items[0]       # "Python"
items[-1]      # "Go"
items[1:3]     # ["Java", "C++"]
items[:2]      # first two
items[::2]     # every second item
items[::-1]    # reversed copy
```

Slice syntax is `sequence[start:stop:step]`. Start is included; stop is
excluded. Slicing creates a new outer list.

### Adding and updating

``` python
items = [10, 20]
items.append(30)        # add one object at the end
items.extend([40, 50])  # add each element from iterable
items.insert(1, 15)     # insert at index
items[0] = 99           # update by index
items[1:3] = [7, 8]     # replace a slice
```

`append([3, 4])` adds the whole list as one nested element;
`extend([3, 4])` adds its elements individually.

### Removing

``` python
items = ["a", "b", "c", "b"]
items.remove("b")  # remove first matching value; ValueError if absent
last = items.pop() # remove and return last item
first = items.pop(0)
del items[0]       # delete by index
del items[0:2]     # delete slice
items.clear()      # remove all
```

Use `remove()` when you know the value; use `pop()` when you need the
removed item.

### Common methods and operations

``` python
numbers = [4, 2, 8, 2]
len(numbers)
numbers.count(2)
numbers.index(8)    # ValueError if absent
2 in numbers
numbers.copy()
numbers.sort()      # mutates list; returns None
numbers.reverse()   # mutates list
sorted(numbers)     # returns a new sorted list
min(numbers)
max(numbers)
sum(numbers)
```

### Copying

``` python
original = [1, 2, 3]
alias = original       # same list; changes visible through both names
shallow = original.copy()
also_shallow = original[:]
```

A shallow copy creates a new outer list but does not recursively copy
nested mutable objects. Use `copy.deepcopy()` when a recursive copy is
required.

## 2. Tuples

A **tuple** is an ordered, immutable collection, useful for fixed
groupings of values.

``` python
point = (10, 20)
person = ("Alex", 21, "Developer")
empty = ()
single = (5,)  # comma creates a one-item tuple
not_tuple = (5)  # integer
```

### Access and methods

``` python
values = ("a", "b", "c", "b")
values[0]
values[-1]
values[1:3]
values[::-1]
values.count("b")
values.index("c")
len(values)
"b" in values
```

Tuples support indexing and slicing but cannot be changed in place:

``` python
# point[0] = 99  # TypeError
point = (99,) + point[1:]  # create a new tuple
```

Immutability is shallow: a mutable object inside a tuple can still
change.

``` python
data = ([1, 2], "fixed")
data[0].append(3)  # allowed: the nested list is mutable
```

### Packing and unpacking

``` python
person = ("Alex", 21, "Developer")  # packing
name, age, role = person            # unpacking
first, *middle, last = (1, 2, 3, 4, 5)
```

A tuple can be a dictionary key if all its elements are hashable.

## 3. Sets

A **set** stores unique, hashable elements. It is useful for
de-duplication, membership tests, and mathematical set operations.

``` python
values = {1, 2, 2, 3}  # duplicates removed
empty = set()          # {} is an empty dictionary
```

Sets do not support positional indexing or slicing. Do not rely on
iteration order.

### Add and remove

``` python
values = {1, 2, 3}
values.add(4)
values.update([5, 6], (7, 8))
values.remove(2)   # KeyError if missing
values.discard(99) # safe if missing
item = values.pop() # arbitrary element; don't rely on which
values.clear()
```

### Set algebra

For `a = {1, 2, 3}` and `b = {3, 4, 5}`:

  Operation              Operator   Result
  ---------------------- ---------- -------------------
  Union                  `a \| b`   `{1, 2, 3, 4, 5}`
  Intersection           `a & b`    `{3}`
  Difference             `a - b`    `{1, 2}`
  Symmetric difference   `a ^ b`    `{1, 2, 4, 5}`

Methods: `union()`, `intersection()`, `difference()`,
`symmetric_difference()`.

In-place variants: `update()`, `intersection_update()`,
`difference_update()`, `symmetric_difference_update()`.

### Membership and relationships

``` python
3 in a
9 not in a
{1, 2}.issubset(a)
a.issuperset({1, 2})
a.isdisjoint({8, 9})
```

Set membership is typically average-case O(1). Elements must be
hashable; lists and dictionaries cannot be set elements.

### Frozenset

`frozenset` is an immutable set. It supports set operations but cannot
be changed, and can be used as a dictionary key when its elements are
hashable.

``` python
fixed = frozenset([1, 2, 2, 3])
```

## 4. Dictionaries

A **dictionary** is a mutable key-value mapping, commonly implemented
using a hash table. It preserves insertion order as a language guarantee
since Python 3.7.

``` python
student = {"name": "Alex", "age": 21}
empty = {}
```

Keys must be hashable and unique; values can be any type. Assigning an
existing key updates its value.

### Create and access

``` python
dict(name="Sam", age=22)
dict([("a", 1), ("b", 2)])
student["name"]                 # KeyError if missing
student.get("grade")            # None if missing
student.get("grade", "Unknown") # default if missing
```

### Add and update

``` python
student["grade"] = "A"
student["age"] = 22
student.update({"city": "Pune", "active": True})
student.setdefault("active", False)
```

`setdefault()` returns the existing value if present; otherwise it
inserts the default and returns it.

### Remove

``` python
student.pop("age")             # remove key and return value
student.pop("missing", None)   # default avoids KeyError
student.popitem()              # remove last inserted pair
del student["name"]
student.clear()
```

### Views and iteration

``` python
student.keys()
student.values()
student.items()

for key in student:
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key, value)
```

Views are dynamic and reflect dictionary changes. `in` checks keys by
default.

### Copy and merge

``` python
a = {"x": 1, "y": 2}
b = {"y": 99, "z": 3}
merged = a | b       # new dict; right side wins duplicate keys
a.update(b)          # mutate a
copy_of_a = a.copy() # shallow copy
```

Dictionary lookup is typically average-case O(1).

## 5. Collection comparison

  --------------------------------------------------------------------------------
  Feature        List           Tuple          Set                  Dictionary
  -------------- -------------- -------------- -------------------- --------------
  Ordered        Yes            Yes            No positional order  Insertion
                                                                    order

  Mutable        Yes            No             Yes                  Yes

  Duplicates     Yes            Yes            No duplicate         No duplicate
                                               elements             keys

  Access         Index          Index          Membership           Key

  Slicing        Yes            Yes            No                   No

  Typical use    Changeable     Fixed grouping Uniqueness/lookups   Key-value
                 sequence                                           mapping
  --------------------------------------------------------------------------------

Choose based on the operation you need: - List: ordered sequence that
changes. - Tuple: fixed grouping. - Set: uniqueness and membership. -
Dictionary: lookup by key.

## 6. Comprehensions

A comprehension builds a new collection from an iterable, optionally
transforming and filtering elements.

### List comprehension

``` python
numbers = [1, 2, 3, 4, 5]
squares = [n ** 2 for n in numbers]
evens = [n for n in numbers if n % 2 == 0]
labels = ["even" if n % 2 == 0 else "odd" for n in numbers]
```

Equivalent loop:

``` python
squares = []
for n in numbers:
    squares.append(n ** 2)
```

### Set comprehension

Creates a set, so duplicate results are removed.

``` python
numbers = [1, 2, 2, 3, 4]
unique_squares = {n ** 2 for n in numbers}
even_values = {n for n in numbers if n % 2 == 0}
```

### Dictionary comprehension

Creates key-value pairs. If generated keys repeat, the later value wins.

``` python
numbers = [1, 2, 3, 4]
square_map = {n: n ** 2 for n in numbers}
even_map = {n: n ** 2 for n in numbers if n % 2 == 0}
```

### Nested comprehensions

``` python
pairs = [(x, y) for x in [1, 2] for y in ["a", "b"]]
matrix = [[1, 2], [3, 4]]
flattened = [value for row in matrix for value in row]
```

Use comprehensions for short, readable transformations. Prefer a regular
loop when logic becomes complex or includes multiple side effects.

## 7. Quick revision

-   **List:** ordered, mutable, allows duplicates.
-   **Tuple:** ordered, immutable, allows duplicates.
-   **Set:** unique hashable elements; no indexing.
-   **Dictionary:** insertion-ordered key-value mapping; unique hashable
    keys.
-   `append()` adds one object; `extend()` adds items from an iterable.
-   `remove()` removes by value; `pop()` removes and returns.
-   `sort()` mutates; `sorted()` returns a new list.
-   One-item tuple needs a comma: `(5,)`.
-   `dict.get()` safely reads a possibly missing key.
-   Comprehensions create new collections.
