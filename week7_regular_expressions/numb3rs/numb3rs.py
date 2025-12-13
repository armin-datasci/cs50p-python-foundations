"""
implement a function called validate that expects an IPv4 address as input as a str and then returns True or False, respectively,
either that input is a valid IPv4 address or not.

structure numb3rs.py as follows, wherein you’re welcome to modify main and/or implement other functions as you see fit,
but you may not import any other libraries. You’re welcome, but not required, to use re and/or sys.
"""

import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    matches = re.search(r"^([0-9]|[0-9][0-9]|1[0-9][0-9]|2[0-5][0-5])?\.([0-9]|[0-9][0-9]|1[0-9][0-9]|2[0-5][0-5])?\.([0-9]|[0-9][0-9]|1[0-9][0-9]|2[0-5][0-5])?\.([0-9]|[0-9][0-9]|1[0-9][0-9]|2[0-5][0-5])?$", ip)
    if matches:
        print(f"IPv4: {matches.group(1)}.{matches.group(2)}.{matches.group(3)}.{matches.group(4)} is valid")
        return True
    else:
        print(f"IPv4: {ip} is not valid")
        return False


if __name__ == "__main__":
    main()