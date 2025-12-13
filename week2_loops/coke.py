"""
suppose that a machine sells bottles of Coca-Cola (Coke) for 50 cents and only accepts coins in these denominations:
25 cents, 10 cents, and 5 cents.

prompt the user to insert a coin, one at a time, each time informing the user of the amount due.
once the user has inputted at least 50 cents, output how many cents in change the user is owed.
assume that the user will only input integers, and ignore any integer that isn’t an accepted denomination.
"""

cents = 0
amount_due = 50
print("Amount due: ", amount_due)

while True:
    coin = int(input("Insert a coin (denominations: 25, 10, 5): "))
    if coin not in (5, 10, 25):
        print("Amount due: ", amount_due)

    elif coin == 5:
        amount_due = amount_due - coin
        cents += 5
        if cents >= 50 and amount_due <= 0:
            print("Change Owed: ", abs(amount_due))
            break
        else:
            print("Amount due: ", amount_due)

    elif coin == 10:
        amount_due = amount_due - coin
        cents += 10
        if cents >= 50 and amount_due <= 0:
            print("Change Owed: ", abs(amount_due))
            break
        else:
            print("Amount due: ", amount_due)

    elif coin == 25:
        amount_due = amount_due - coin
        cents += 25
        if cents >= 50 and amount_due <= 0:
            print("Change Owed: ", abs(amount_due))
            break
        else:
            print("Amount due: ", amount_due)  



## Simpler version!
# cents = 0
# while cents != 50:
#     print("Amount due: ", 50 - cents)
#     coin = int(input("Insert a coin: "))
#     if coin in (25, 10, 5):
#         cents += coin
#         if cents >= 50:
#             print("Changed Owed: ", cents - 50)
#             break
#     continue