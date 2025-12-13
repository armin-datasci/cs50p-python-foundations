def main():
    """
    Measure the amount of money should be considered as the tip based on the price of order
    test-case:
            dollars = $50.00
            percent = 15%
            tip = $7.50
    """
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(price : str) -> float:
    # TODO
    return float(price.lstrip("$"))


def percent_to_float(percentage : str) -> float:
    # TODO 
    return float(percentage.rstrip("%")) / 100

if __name__ == "__main__":
    main()