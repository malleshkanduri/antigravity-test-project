"""
__init__.py
===========

WHY THIS FILE IS NEEDED:
1. PACKAGE MARKER: It tells Python "Treat this directory as a package containing modules".
   Without it, Python might just see a folder of loose scripts.

2. INITIALIZATION CODE: It runs automatically when you import the package.
   (Like a static block in a Java class, but for the whole package).

3. EXPORT CONTROL: It decides what is visible when you type `from package_demo import *`.

JAVA COMPARISON:
- Java: Packages are just folders. No special file needed.
- Python: Needs `__init__.py` to explicitly declare a folder as a package (mostly).
"""

from .math_utils import Calculator

# This allows: from package_demo import Calculator
# Instead of: from package_demo.math_utils import Calculator
