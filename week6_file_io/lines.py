"""
one way to measure the complexity of a program is to count its number of lines of code (LOC), excluding blank lines and comments.

program that expects exactly one command-line argument, the name (or path) of a Python file
outputs the number of lines of code in that file, excluding comments and blank lines.

    if the user does not specify exactly one command-line argument, or
    if the specified file’s name does not end in .py, or
    if the specified file does not exist, the program should instead exit via sys.exit.

assume that any line that starts with #, optionally preceded by whitespace, is a comment. (A docstring should not be considered a comment.) Assume that any line that only contains whitespace is blank.
"""

import sys
import os

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

else:
    # if len(sys.argv) == 2:
    try:
        file_name = sys.argv[1]
        dir = "E:/Routine/2- Data science track/0- CS50 Python/6- file IO/costumes/"
        file_path =  dir + file_name

        if file_name.lower().endswith(".txt"):
            sys.exit("Not a Python file")

        elif file_name.lower().endswith(".py") and not os.path.exists(file_path):
            sys.exit(f"{file_name} does not exist!")

    except FileNotFoundError:
        print("File does not exist")

    else:
        with open(file_path) as file:
            lines = file.readlines()
    
        print("Number of all lines: ", len(lines))
        LOC = len(lines)
        for line in lines:
            if line.startswith("#"):
                LOC -= 1
                # print(f"{line} is considered comment")
            if line.rstrip() == "":
                LOC -= 1
                # print("line is blank")

        print("Number of all lines, excluding comments and blank lines: ", LOC)