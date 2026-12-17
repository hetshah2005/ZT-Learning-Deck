# Python String Manipulation

## 1. String Formatting with f-strings

An f-string lets you embed Python expressions directly inside a string by placing them inside `{}`.

```python
name = "Asha"
age = 21

message = f"{name} is {age} years old."
print(message)
```

### Why use f-strings?
- They are readable and concise.
- Expressions are evaluated when the f-string is created.
- They support formatting numbers, dates, alignment, and precision.

```python
price = 1234.567
print(f"Price: ${price:.2f}")       # 2 digits after the decimal
print(f"{'Python':>10}")            # right-align in width 10
print(f"{42:04d}")                  # zero-pad: 0042
```

**Important:** Expressions inside `{}` are evaluated at runtime. For untrusted text, do not use `eval()` to build strings.

## 2. Slicing

Slicing extracts part of a sequence, such as a string or list.

```python
text = "PYTHON"
print(text[1:4])    # YTH
print(text[:3])     # PYT
print(text[3:])     # HON
print(text[::2])    # PTO
print(text[::-1])   # NOHTYP
```

Syntax:

```python
sequence[start:stop:step]
```

- `start`: index to begin at; included.
- `stop`: index to stop before; excluded.
- `step`: how many positions to move each time.
- Negative indexes count from the end (`-1` is the last item).
- Omitting a value uses a default based on the step direction.

Strings are **immutable**: slicing creates a new string; it does not modify the original.

## 3. Regex Basics (`re`)

Regular expressions describe text patterns. Python's built-in `re` module can search, validate, extract, split, and replace text based on those patterns.

```python
import re

text = "Contact support@example.com or sales@example.org"

emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
print(emails)
```

### Common regex symbols

| Pattern | Meaning |
|---|---|
| `.` | Any character except newline (normally) |
| `\d` | A digit |
| `\w` | A word character |
| `\s` | Whitespace |
| `+` | One or more repetitions |
| `*` | Zero or more repetitions |
| `?` | Zero or one repetition |
| `{m,n}` | Between `m` and `n` repetitions |
| `^` | Start of string/line |
| `$` | End of string/line |
| `[abc]` | One character from the set |
| `[^abc]` | One character not in the set |
| `( ... )` | Capturing group |

Use raw strings such as `r"\d+"` for regex patterns so Python does not interpret backslashes as ordinary string escapes.

### Useful `re` functions

```python
re.search(pattern, text)       # first match anywhere
re.match(pattern, text)        # match only at the beginning
re.fullmatch(pattern, text)    # entire string must match
re.findall(pattern, text)      # all non-overlapping matches
re.sub(pattern, replacement, text)  # replace matches
re.split(pattern, text)        # split at matches
```

**Important distinction:** `match()` checks only from the beginning; `fullmatch()` checks the entire string. Regex is useful for structured text, but complex formats such as email addresses and URLs can have edge cases. Use a dedicated parser or validator when correctness matters.

## 4. Common String Methods

String methods return new strings because strings cannot be changed in place.

```python
text = "  Hello, Python!  "

text.strip()              # remove leading/trailing whitespace
text.lstrip()             # remove leading whitespace
text.rstrip()             # remove trailing whitespace
text.upper()              # uppercase
text.lower()              # lowercase
text.title()              # title case
text.capitalize()         # uppercase first character
text.replace("Python", "World")
text.startswith("Hello")  # boolean
text.endswith("!")        # boolean
text.find("Python")       # index, or -1 if not found
text.count("l")           # occurrence count
```

### Splitting and joining

```python
csv_text = "red,green,blue"
colors = csv_text.split(",")       # ["red", "green", "blue"]

result = " | ".join(colors)        # "red | green | blue"
```

- `split(separator)` breaks a string into a list.
- `join(iterable)` combines strings using the string before `.join()`.
- `split()` with no separator splits on runs of whitespace.
- `join()` expects an iterable of strings; convert non-string values first if needed.

### Checking string contents

```python
"123".isdigit()        # True
"hello".isalpha()      # True
"hello123".isalnum()   # True
"   ".isspace()        # True
"python".islower()     # True
"PYTHON".isupper()     # True
```

## Practical guidance

- Prefer f-strings for readable interpolation.
- Remember that slice stop indexes are exclusive.
- Use regex when the problem is genuinely pattern-based; avoid using it as a substitute for parsing structured formats.
- Use `.strip()` on user input when surrounding whitespace should be ignored.
- Use `.casefold()` rather than `.lower()` for more aggressive Unicode-insensitive comparisons.
- String methods do not mutate the original string.
