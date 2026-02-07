"""
Package Import Demo
===================

Demonstrates how to import from packages and modules.

Java:
import com.myapp.utils.Calculator;

Python:
from package_demo.math_utils import Calculator
OR
import package_demo.math_utils
"""

import sys
import os

# Add the parent directory to sys.path so we can import the sibling package 'package_demo'
# if we are running this script directly from within the package folder or somewhere else.
# For this demo, we assume we are running from the root 'python_for_java_devs' or similar,
# but to be safe/explicit for this standalone example:
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

# 1. Import module
from package_demo import math_utils

# 2. Import specific class from module
from package_demo.math_utils import Calculator

# 3. Import exposed class from __init__.py
from package_demo import Calculator as CalcAlias

def main():
    print("--- Package Import Demo ---")
    
    # Using method 1
    sum_val = math_utils.add(10, 5)
    print(f"Adding via module import: 10 + 5 = {sum_val}")

    # Using method 2
    calc = Calculator()
    prod = calc.multiply(4, 3)
    print(f"Multiplying via class import: 4 * 3 = {prod}")

    # Using method 3
    calc2 = CalcAlias()
    print(f"Multiplying via alias import: 10 * 10 = {calc2.multiply(10, 10)}")

if __name__ == "__main__":
    main()
