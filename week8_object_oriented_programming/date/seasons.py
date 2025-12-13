"""
implement a program that prompts the user for their date of birth in YYYY-MM-DD format and
then sings prints how old they are in minutes, rounded to the nearest integer, using English words instead of numerals,
just like the song from Rent, without any and between words. Since a user might not know the time at which they were born,
assume, for simplicity, that the user was born at midnight (i.e., 00:00:00) on that date.

And assume that the current time is also midnight. In other words, even if the user runs the program at noon,
assume that it’s actually midnight, on the same date.
Use datetime.date.today to get today’s date, per docs.python.org/3/library/datetime.html#datetime.date.today.

Structure your program per the below, not only with a main function but also with one or more other functions as well:
test-cases:
    January 1, 2000
    1999-01-01
"""

from datetime import date
import re
import sys
from num2words import num2words # type: ignore

def main():
    date_of_birth = input("Enter your date of birth: ")
    time = birth(date_of_birth)
    print(time, "minutes")


def birth(d):
    match_date = re.search(r"^(\d{4})-(\d{2})-(\d{2})$", d)

    if not match_date:
        sys.exit("Invalid date format")
    
    year, month, day = int(match_date.group(1)), int(match_date.group(2)), int(match_date.group(3))

    try:
        dob = date(year, month, day)    # constructor call to date class
    except ValueError:
        sys.exit("Invalid date!")

    today = date.today()                # today() is a class method
    delta = today - dob                 # The difference of two date objects returns a timedelta object representing a duration or time span and not date
    minutes = delta.days * 24 * 60      # calculating total minutes in one year for all days of difference
    num_in_words = num2words(minutes).replace(" and ", " ")     # num2words module has a function the same name converting numeral to words

    return num_in_words


if __name__ == "__main__":
    main()