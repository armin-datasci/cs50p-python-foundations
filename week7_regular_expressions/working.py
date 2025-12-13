"""
implement a function called convert that expects a str in any of the 12-hour formats below and
returns the corresponding str in 24-hour format (i.e., 9:00 to 17:00).
Expect that AM and PM will be capitalized (with no periods therein) and that there will be a space before each.
Assume that these times are representative of actual times, not necessarily 9:00 AM and 5:00 PM specifically.


Raise a ValueError instead if the input to convert is not in either of those formats or
if either time is invalid (e.g., 12:60 AM, 13:00 PM, etc.).
But do not assume that someone’s hours will start ante meridiem and end post meridiem;
someone might work late and even long hours (e.g., 5:00 PM to 9:00 AM).

Structure working.py as follows, wherein you’re welcome to modify main and/or implement other functions as you see fit,
but you may not import any other libraries. You’re welcome, but not required, to use re and/or sys.

test-cases:
    input:
        9:00 AM to 5:00 PM
        9 AM to 5 PM
        9:00 AM to 5 PM
        9 AM to 5:00 PM
    output:
        9:00 to 17:00
"""

import re

def main():
    print(convert(input("Hours: ")))


def convert(s):
    """
    matches: an hour (1–2 digits), optional minutes (e.g., :00), space, AM or PM, spaces, "to", spaces, hour (1–2 digits),
    optional minutes, space, AM or PM
    regex: r'\d{1,2}(?::[0-5][0-9])?\s(AM|PM)'
    """

    # Pattern that matches "H or HH" optionally with ":MM", then AM/PM
    pattern = r"(\d{1,2})(?::([0-5][0-9]))?\s+(AM|PM)"

    # Match "X... to Y..."
    # Equivalant to that: (\d{1,2})(?::[0-5][0-9])? (AM|PM) to (\d{1,2})(?::[0-5][0-9])? (AM|PM)
    match = re.fullmatch(rf"{pattern} to {pattern}", s)
    if not match:
        raise ValueError("Invalid format")

    h1, m1, p1, h2, m2, p2 = match.group(1), match.group(2), match.group(3), \
                            match.group(4), match.group(5), match.group(6)
    
    # If minutes missing → 00
    m1 = m1 if m1 else "00"
    m2 = m2 if m2 else "00"


    # Validate minutes
    if not (0 <= int(m1) < 60 and 0 <= int(m2) < 60):
        raise ValueError("Invalid minutes")

    # Convert the two times to 24-hour format
    t1 = to_24(int(h1), int(m1), p1)
    t2 = to_24(int(h2), int(m2), p2)

    return f"{t1} to {t2}"

def to_24(hour: int, minute: int, period: str) -> str:

    """
    Colons in parameters (:) → Type hints for parameters

    Arrow before colon (->) → Type hint for the return value
    """

    if not 1 <= hour <= 12:
        raise ValueError("Invalid hour")
    
    if period == "AM":
        if hour == 12:  # midnight
            hour = 0
    else:  # PM
        if hour != 12:  # 1 PM → 13, ... 11 PM → 23
            hour += 12
    
    return f"{hour:02}:{minute:02}"

if __name__ == "__main__":
    main()