"""
Python String Manipulation
Run: python string_manipulation.py

This file demonstrates f-strings, slicing, regular expressions,
and common string methods using only the Python standard library.
"""

import re


def section(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def demo_f_strings():
    section("1. STRING FORMATTING (F-STRINGS)")

    name = "Asha"
    age = 21
    price = 1234.567

    print(f"Name: {name}")
    print(f"{name} is {age} years old.")
    print(f"Price to 2 decimal places: ${price:.2f}")
    print(f"Right-aligned text: {'Python':>12}")
    print(f"Zero-padded number: {42:04d}")
    print(f"Calculation inside f-string: {10} + {5} = {10 + 5}")


def demo_slicing():
    section("2. STRING SLICING")

    text = "PYTHON"

    print(f"Original string: {text}")
    print(f"text[1:4]  -> {text[1:4]}")
    print(f"text[:3]   -> {text[:3]}")
    print(f"text[3:]   -> {text[3:]}")
    print(f"text[::2]  -> {text[::2]}")
    print(f"text[::-1] -> {text[::-1]}")
    print(f"text[-3:]  -> {text[-3:]}")

    # Slicing also works with lists.
    numbers = [10, 20, 30, 40, 50]
    print(f"List slice numbers[1:4] -> {numbers[1:4]}")


def demo_regex():
    section("3. REGULAR EXPRESSIONS (re)")

    text = "Contact support@example.com or sales@example.org"
    email_pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    print(f"Text: {text}")
    print(f"Emails found: {re.findall(email_pattern, text)}")

    sample = "Order numbers: 125, 208, and 999"
    print(f"Digits found: {re.findall(r'\d+', sample)}")

    phone_text = "Call 987-654-3210 tomorrow"
    phone_pattern = r"\d{3}-\d{3}-\d{4}"
    match = re.search(phone_pattern, phone_text)
    print(f"Phone match: {match.group() if match else 'No match'}")

    username = "developer_01"
    username_pattern = r"[A-Za-z][A-Za-z0-9_]{2,15}"
    print(
        f"Username fully valid: "
        f"{bool(re.fullmatch(username_pattern, username))}"
    )

    messy_text = "Python     is\tfun"
    print(f"Whitespace normalized: {re.sub(r'\s+', ' ', messy_text)}")

    csv_like = "apple,banana;orange"
    print(f"Split on comma or semicolon: {re.split(r'[,;]', csv_like)}")


def demo_string_methods():
    section("4. COMMON STRING METHODS")

    text = "  Hello, Python!  "

    print(f"Original:       {text!r}")
    print(f"strip():        {text.strip()!r}")
    print(f"lstrip():       {text.lstrip()!r}")
    print(f"rstrip():       {text.rstrip()!r}")
    print(f"upper():        {text.upper()!r}")
    print(f"lower():        {text.lower()!r}")
    print(f"title():        {text.title()!r}")
    print(f"capitalize():   {text.capitalize()!r}")
    print(f"replace():      {text.replace('Python', 'World')!r}")
    print(f"startswith():   {text.strip().startswith('Hello')}")
    print(f"endswith():     {text.strip().endswith('!')}")
    print(f"find():         {text.find('Python')}")
    print(f"count():        {text.count('l')}")

    print("\nSplitting and joining:")
    csv_text = "red,green,blue"
    colors = csv_text.split(",")
    print(f"split():        {colors}")
    print(f"join():         {' | '.join(colors)}")

    whitespace_text = "Python   handles\twhitespace"
    print(f"split() default:{whitespace_text.split()}")

    print("\nContent checks:")
    checks = ["123", "hello", "hello123", "   ", "python", "PYTHON"]
    for value in checks:
        print(
            f"{value!r}: "
            f"isdigit={value.isdigit()}, "
            f"isalpha={value.isalpha()}, "
            f"isalnum={value.isalnum()}, "
            f"isspace={value.isspace()}, "
            f"islower={value.islower()}, "
            f"isupper={value.isupper()}"
        )


def demo_immutability_and_casefold():
    section("5. STRING IMMUTABILITY AND CASEFOLD")

    original = "  Python  "
    cleaned = original.strip()

    print(f"Original remains: {original!r}")
    print(f"New stripped string: {cleaned!r}")

    first = "Straße"
    second = "STRASSE"
    print(f"casefold comparison: {first.casefold() == second.casefold()}")


def main():
    demo_f_strings()
    demo_slicing()
    demo_regex()
    demo_string_methods()
    demo_immutability_and_casefold()

    section("END OF STRING MANIPULATION DEMOS")


if __name__ == "__main__":
    main()
