"""
PYTHON COLLECTIONS — RUNNABLE EXAMPLES

Run:
    python python_data_structures.py

Demonstrates list, tuple, set, dictionary operations and all three
common collection comprehensions. No user input is required.
"""


def heading(title):
    print("\n" + "=" * 68)
    print(title)
    print("=" * 68)


def section(title):
    print("\n--- " + title + " ---")


def lists_demo():
    heading("1. LISTS")

    section("Creation")
    empty = []
    values = [10, 20, 30, 20]
    mixed = ["Alex", 21, True, 3.5]
    repeated = [0] * 4
    from_range = list(range(5))
    print("Creation:", empty, values, mixed, repeated, from_range)

    section("Indexing and slicing")
    print("Index 0 / -1:", values[0], values[-1])
    sequence = [0, 1, 2, 3, 4, 5, 6]
    print("Slices:", sequence[1:4], sequence[:3], sequence[3:])
    print("Step/reverse/negative:", sequence[::2], sequence[::-1], sequence[-3:])

    section("Adding elements")
    items = [10, 20]
    items.append(30)
    items.extend([40, 50])
    items.insert(1, 15)
    print("append/extend/insert:", items)

    a = [1, 2]
    a.append([3, 4])
    b = [1, 2]
    b.extend([3, 4])
    print("append nested vs extend:", a, b)

    section("Updating elements")
    items[0] = 99
    items[1:3] = [7, 8]
    print("Update index and slice:", items)

    section("Removing elements")
    removal = ["a", "b", "c", "b"]
    removal.remove("b")
    print("remove first matching value:", removal)
    print("pop last:", removal.pop(), removal)
    print("pop index:", removal.pop(0), removal)
    del removal[0]
    print("del index:", removal)
    deletion = [0, 1, 2, 3, 4]
    del deletion[1:3]
    print("del slice:", deletion)
    deletion.clear()
    print("clear:", deletion)

    section("Searching and information")
    nums = [4, 2, 8, 2, 10]
    print("len/count/index:", len(nums), nums.count(2), nums.index(8))
    print("in/not in:", 8 in nums, 99 not in nums)

    section("Sorting and reversing")
    sortable = [4, 1, 3, 2]
    sortable.sort()
    print("sort ascending:", sortable)
    sortable.sort(reverse=True)
    print("sort descending:", sortable)
    names = ["sam", "Alex", "mira"]
    names.sort(key=str.lower)
    print("sort with key:", names)
    names.reverse()
    print("reverse in place:", names)
    original = [4, 1, 3, 2]
    print("sorted copy:", sorted(original), "original:", original)

    section("Built-in functions")
    print("min/max/sum/any/all:",
          min(nums), max(nums), sum(nums),
          any(n > 5 for n in nums), all(n > 0 for n in nums))

    section("Aliasing and copying")
    original = [1, 2, 3]
    alias = original
    alias.append(4)
    print("Alias changes original:", original)
    copied = original.copy()
    copied.append(5)
    print("Shallow copy:", copied, "original:", original)

    import copy
    nested = [[1, 2], [3, 4]]
    shallow = nested.copy()
    shallow[0].append(99)
    print("Shallow nested mutation affects original:", nested)
    deep = copy.deepcopy(nested)
    deep[0].append(100)
    print("Deep copy:", deep, "original:", nested)


def tuples_demo():
    heading("2. TUPLES")

    section("Creation and immutability")
    empty = ()
    values = (10, 20, 30, 20)
    packed = 1, 2, 3
    single = (5,)
    not_tuple = (5)
    print("Creation:", empty, values, packed, single, type(single), type(not_tuple))
    print("From iterable:", tuple([1, 2]), tuple("cat"))

    section("Indexing, slicing and methods")
    print("Index/slice:", values[0], values[-1], values[1:3], values[::-1])
    print("Methods and built-ins:", values.count(20), values.index(30),
          len(values), 20 in values)

    section("Unpacking and swapping")
    person = ("Alex", 21, "Developer")
    name, age, role = person
    print("Unpacking:", name, age, role)
    first, *middle, last = (1, 2, 3, 4, 5)
    print("Extended unpacking:", first, middle, last)

    a, b = "left", "right"
    a, b = b, a
    print("Swap:", a, b)

    section("Immutability and dictionary keys")
    # Tuples are immutable: values[0] = 99 raises TypeError.
    original = (10, 20, 30)
    new_tuple = (99,) + original[1:]
    print("New tuple instead of mutation:", original, new_tuple)

    # Immutability is shallow; nested list remains mutable.
    nested = ([1, 2], "fixed")
    nested[0].append(3)
    print("Mutable item inside tuple:", nested)

    # Tuple can be a key if all elements are hashable.
    coordinate_map = {(10, 20): "point"}
    print("Tuple dictionary key:", coordinate_map[(10, 20)])


def sets_demo():
    heading("3. SETS AND FROZENSETS")

    section("Creation and duplicate removal")
    empty = set()
    values = {1, 2, 2, 3}
    print("Empty/set removes duplicates:", empty, values)
    print("{} is dict:", type({}), "set() is set:", type(set()))

    section("Adding and removing elements")
    values.add(4)
    values.update([5, 6, 6], (7, 8))
    print("add/update:", values)

    values.remove(8)       # KeyError if absent
    values.discard(99)     # safe if absent
    print("remove/discard:", values)
    print("pop arbitrary element:", values.pop(), values)

    clear_set = {1, 2}
    clear_set.clear()
    print("clear:", clear_set)

    section("Membership and set operations")
    sample = {"Python", "Java", "Go"}
    print("Membership/length:", "Python" in sample, "Rust" not in sample, len(sample))

    a, b = {1, 2, 3}, {3, 4, 5}
    print("Union:", a | b, a.union(b))
    print("Intersection:", a & b, a.intersection(b))
    print("Difference:", a - b, a.difference(b))
    print("Symmetric difference:", a ^ b, a.symmetric_difference(b))
    print("Subset/superset/disjoint:",
          {1, 2}.issubset(a), a.issuperset({1, 2}), a.isdisjoint({8, 9}))

    section("In-place operations and frozenset")
    working = {1, 2}
    working.update({2, 3})
    print("update:", working)
    working.intersection_update({2, 3, 4})
    print("intersection_update:", working)
    working.difference_update({3})
    print("difference_update:", working)
    working.symmetric_difference_update({1, 5})
    print("symmetric_difference_update:", working)

    fixed = frozenset([1, 2, 2, 3])
    print("frozenset and union:", fixed, fixed | {3, 4})
    frozen_map = {fixed: "valid key"}
    print("frozenset as dict key:", frozen_map[fixed])
    # fixed.add(4) raises AttributeError.


def dictionaries_demo():
    heading("4. DICTIONARIES")

    section("Creation and access")
    empty = {}
    student = {"name": "Alex", "age": 21, "course": "Python"}
    keyword_dict = dict(name="Sam", age=22)
    pair_dict = dict([("a", 1), ("b", 2)])
    key_dict = dict.fromkeys(["x", "y"], 0)
    print("Creation:", empty, student, keyword_dict, pair_dict, key_dict)

    duplicate_keys = {"a": 1, "a": 2}
    print("Duplicate key: later value wins:", duplicate_keys)

    print("Index/get/default:",
          student["name"], student.get("age"),
          student.get("grade"), student.get("grade", "Unknown"))
    # student["missing"] raises KeyError.

    section("Adding, updating and membership")
    student["grade"] = "A"
    student["age"] = 22
    student.update({"city": "Pune", "active": True})
    print("Assignment/update:", student)
    print("setdefault existing:", student.setdefault("active", False))
    print("setdefault new:", student.setdefault("department", "Engineering"))
    print("After setdefault:", student)

    print("Membership checks keys:", "name" in student, "Alex" in student)
    print("Value membership:", "Alex" in student.values())

    section("Dictionary views and iteration")
    print("Views:", list(student.keys()), list(student.values()), list(student.items()))
    dynamic_keys = student.keys()
    student["new_field"] = "new"
    print("Dynamic view after adding key:", list(dynamic_keys))

    print("Iterate keys:")
    for key in student:
        print(key)
    print("Iterate values:")
    for value in student.values():
        print(value)
    print("Iterate pairs:")
    for key, value in student.items():
        print(key, value)

    section("Removing elements and copying")
    print("pop:", student.pop("age"))
    print("pop with default:", student.pop("missing", "default"))
    print("popitem (last inserted):", student.popitem())
    del student["name"]
    print("After del:", student)

    clear_dict = {"x": 1, "y": 2}
    clear_dict.clear()
    print("clear:", clear_dict)

    original = {"numbers": [1, 2], "name": "Alex"}
    alias = original
    alias["name"] = "Sam"
    print("Alias affects original:", original)
    copied = original.copy()
    copied["name"] = "Jordan"
    print("Shallow copy top-level update:", copied, original)
    copied["numbers"].append(3)
    print("Nested object shared by shallow copy:", original)

    section("Merging dictionaries")
    left = {"x": 1, "y": 2}
    right = {"y": 99, "z": 3}
    print("Merge with | (right wins):", left | right)
    left.update(right)
    print("update mutates left:", left)
    print("Length:", len(left))


def list_comprehensions_demo():
    heading("5. LIST COMPREHENSIONS")

    section("Transforming and filtering")
    numbers = [1, 2, 3, 4, 5, 6]
    print("Transform:", [n ** 2 for n in numbers])
    print("Filter:", [n for n in numbers if n % 2 == 0])
    print("Transform + filter:", [n ** 2 for n in numbers if n % 2 == 0])
    print("Conditional expression:",
          ["even" if n % 2 == 0 else "odd" for n in numbers])

    section("String and nested comprehensions")
    names = [" alex ", "SAM", " Mira "]
    print("String cleanup:", [name.strip().title() for name in names])

    matrix = [[1, 2], [3, 4], [5, 6]]
    print("Flatten nested list:", [value for row in matrix for value in row])

    squares = []
    for n in numbers:
        squares.append(n ** 2)
    print("Equivalent traditional loop:", squares)


def set_comprehensions_demo():
    heading("6. SET COMPREHENSIONS")

    section("Transforming, filtering and removing duplicates")
    numbers = [1, 2, 2, 3, 4, 4, 5]
    print("Transform; duplicates removed:", {n ** 2 for n in numbers})
    print("Filter:", {n for n in numbers if n % 2 == 0})
    print("Transform + filter:",
          {n ** 2 for n in numbers if n % 2 == 0})

    words = ["python", "java", "python", "go"]
    print("Unique first letters:", {word[0] for word in words})


def dictionary_comprehensions_demo():
    heading("7. DICTIONARY COMPREHENSIONS")

    section("Creating and filtering key-value pairs")
    numbers = [1, 2, 3, 4, 5]
    print("Number -> square:", {n: n ** 2 for n in numbers})
    print("Filtered mapping:",
          {n: n ** 2 for n in numbers if n % 2 == 0})

    names = ["alex", "sam", "mira"]
    print("Name -> length:", {name: len(name) for name in names})

    section("Transforming an existing dictionary")
    prices = {"pen": 10, "book": 50, "bag": 500}
    discounted = {
        item: price * 0.9
        for item, price in prices.items()
    }
    print("Transformed dictionary:", discounted)

    words = ["apple", "ant", "banana"]
    print("Repeated generated keys; later value wins:",
          {word[0]: word for word in words})


if __name__ == "__main__":
    lists_demo()
    tuples_demo()
    sets_demo()
    dictionaries_demo()
    list_comprehensions_demo()
    set_comprehensions_demo()
    dictionary_comprehensions_demo()
    print("\nAll collection demonstrations completed.")
