"""
prompts the user for a date, anno Domini, in month-day-year order, formatted like 9/8/1636 or September 8, 1636
wherein the month in the latter might be any of the values in the list below:

["January","February","March","April","May","June","July","August","September","October","November","December"]

then output that same date in YYYY-MM-DD format.
if the user’s input is not a valid date in either format, prompt the user again.
assume that every month has no more than 31 days; no need to validate whether a month has 28, 29, 30, or 31 days.
"""

import re
months = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]

while True:
    try:
        date = input("Enter a date (9/8/1636 or September 8, 1636): ")
        parts = re.split(r'[ ,/]+', date)
    except EOFError as err:
        break
    else:
        if parts[0].isnumeric() and int(parts[0]) > 12 or int(parts[1]) > 31:
            pass
        elif parts[0].isnumeric():
            print(f'{int(parts[2])}' + '-' + f'{int(parts[0]):02}' + '-' + f'{int(parts[1]):02}')
        elif parts[0] in months:
            print(f'{int(parts[2])}' + '-' + f'{months.index(parts[0])+1:02}' + '-' + f'{int(parts[1]):02}')