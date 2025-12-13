"""
The program expects exactly one command-line argument, the name (or path) of a CSV file in Pinocchio’s format,
outputs a table formatted as ASCII art using tabulate, a package on PyPI at pypi.org/project/tabulate.
Format the table using the library’s grid format.
    if the user does not specify exactly one command-line argument, or
    if the specified file’s name does not end in .csv, or
    if the specified file does not exist, the program should instead exit via sys.exit.
"""

import os
import csv
import sys
from tabulate import tabulate # type: ignore

if len(sys.argv) != 2:
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguemnts")

    else:
        # len(sys.argv) > 2:
        sys.exit("Too many command-line arguemnts")

else:
    file_name = sys.argv[1]
    file_path = "E:/Routine/2- Data science track/0- CS50 Python/6- file IO/problem sets/pizza/" + file_name

    if not file_name.lower().endswith(".csv"):
        sys.exit("Not a csv file!")

    elif not os.path.exists(file_path):
        sys.exit("File does not exist!")

orders = []
with open(file_path) as file:
    reader = csv.DictReader(file)
    for row in reader:
        orders.append(row)

print(tabulate(orders, tablefmt='grid'))