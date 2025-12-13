"""
prompts the user for a time and outputs whether it’s breakfast time, lunch time, or dinner time.
if it’s not time for a meal, don’t output anything at all.
assume that the user’s input will be formatted in 24-hour time as #:## or ##:##.

And assume that each meal’s time range is inclusive.
for instance, whether it’s 7:00, 7:01, 7:59, or 8:00, or anytime in between, it’s time for breakfast
"""

def main():
    time = input("What's the time? ")
    return convert(time)

def convert(time):
    hour, minutes = time.split(":")
    time = float(hour + "." + minutes)

    if 7.00 <= time <= 8.00:
        print("breakfast time")
    elif 12.00 <= time <= 13.00:
        print("lunch time")
    elif 18.00 <= time <= 19.00:
        print("dinner time")

if __name__ == "__main__":
    main()