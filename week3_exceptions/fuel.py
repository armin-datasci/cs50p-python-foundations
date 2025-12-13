#######################################################             Basic version            #########################################
"""
prompts the user for a fraction, formatted as X/Y, wherein each of X and Y is a positive integer
outputs, as a percentage rounded to the nearest integer, how much fuel is in the tank.
if, though, 1% or less remains, output E instead to indicate that the tank is essentially empty.
if 99% or more remains, output F instead to indicate that the tank is essentially full.
if, though, X or Y is not an integer, X is greater than Y, or Y is 0, instead prompt the user again.
Be sure to catch any exceptions like ValueError or ZeroDivisionError.
"""

try:
    # Gauge indicator format x/y
    fuel_gauge = input("Fraction: ").split("/")
    percent = round(float(fuel_gauge[0]) / float(fuel_gauge[1]) * 100)
except ZeroDivisionError as err:
    print(err, "is not acceptable")
except ValueError as err:
    print(err)
else:
    if fuel_gauge[0] > fuel_gauge[1]:
        print("x cannot be greater than 1")
    elif percent <= 1:
        print("E")
    elif percent >= 99:
        print("F")
    else:
        print(f"{percent}%")

#######################################################         Infinite loop version         ########################################

# while True:
#     try:
#         fuel_gauge = input("What's gauage indicator(x/y)? ").split("/")
#         percent = round(float(fuel_gauge[0]) / float(fuel_gauge[1]) * 100)
#     except (ZeroDivisionError, ValueError) as err:
#         print(err)
#     else:
#         if fuel_gauge[0] > fuel_gauge[1]:
#             print("x cannot be greater than 1")
#         elif percent <= 1:
#             print("E")
#             break
#         elif percent >= 99:
#             print("F")
#             break
#         else:
#             print(f"{percent} %")
#             break

########################################################        Function version                #########################################

# def main():
#     tank = get_gauge("What's gauage indicator(x/y)? ")
#     print(tank)


# def get_gauge(prompt):
#     while True:
#         try:
#             fuel_gauge = input(prompt).split("/")
#             percent = round(float(fuel_gauge[0]) / float(fuel_gauge[1]) * 100)
#         except (ZeroDivisionError, ValueError) as err:
#             print(err)
#         else:
#             if fuel_gauge[0] > fuel_gauge[1]:
#                 print("x cannot be greater than 1")
#             elif percent <= 1:
#                 return "E"
#             elif percent >= 99:
#                 return "F"
#             else:
#                 return f"{percent} %"

# if __name__ == "__main__":
#     main()