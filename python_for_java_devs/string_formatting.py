"""
String Formatting in Python
===========================
The `f` prefix before a string (e.g., f"Hello {name}") stands for "Formatted String Literal" (or f-string).
It was introduced in Python 3.6 and is the most Pythonic way to format strings.

Java vs Python Comparison:
--------------------------
Java:
    String name = "World";
    System.out.println("Hello " + name);             // Concatenation
    System.out.printf("Hello %s%n", name);           // printf
    String.format("Hello %s", name);                 // String.format

Python:
    name = "World"
    print("Hello " + name)                           # Concatenation (Slow, less readable)
    print("Hello %s" % name)                         # Old C-style (Not recommended)
    print("Hello {}".format(name))                   # .format() (Python 3.0-3.5)
    print(f"Hello {name}")                           # f-string (Python 3.6+ - BEST PRACTICE)
"""

import datetime

def demo_f_strings():
    name = "Java Developer"
    experience = 5
    salary = 120500.50
    now = datetime.datetime.now()

    print("--- 1. Basic Variable Injection ---")
    # Python sees {name} inside the f-string and replaces it with the variable's value.
    message = f"Hello, {name}!"
    print(message)

    print("\n--- 2. Expressions inside f-strings ---")
    # You can do math or method calls directly inside the braces {}
    print(f"Next year you will have {experience + 1} years of experience.")
    print(f"Name in lowercase: {name.lower()}")

    print("\n--- 3. Number Formatting ---")
    # Formatting floats to 2 decimal places, with currency symbol
    # Java: String.format("$%.2f", salary)
    print(f"Current Salary: ${salary:,.2f}") 

    print("\n--- 4. Date Formatting ---")
    # Java: SimpleDateFormat or DateTimeFormatter
    # Python: use standard strftime codes inside the braces
    print(f"Current Time: {now:%Y-%m-%d %H:%M:%S}")

    print("\n--- 5. Debugging Trick (Python 3.8+) ---")
    # Using = inside the f-string prints "variable_name = value"
    # useful for quick debugging without typing the name twice.
    x = 10
    y = 20
    print(f"{x=}, {y=}, {x+y=}")

if __name__ == "__main__":
    demo_f_strings()
