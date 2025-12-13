"""
enable a user to place an order, prompting them for items, one per line
until the user inputs control-d (which is a common way of ending one’s input to a program)
after each inputted item, display the total cost of all items inputted thus far
prefixed with a dollar sign ($) and formatted to two decimal places.

Treat the user’s input case insensitively.
Ignore any input that isn’t an item. Assume that every item on the menu will be titlecased.
"""
menu = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}
total_cost = 0
while True:
    try:
        # Which item do you prefer menu?
        item = input("item: ").title()
    except (EOFError, KeyError) as err:
        print(err)
        break
    else:
        if item in menu:
            total_cost += menu[item]
            print(f"Total cost so far: ${total_cost:.2f}")
        elif item not in menu:
            pass