def main():
    indicator = input("Fraction: ")
    percent = convert(indicator)
    print(gauge(percent))

def convert(fraction):
    try:
        fuel_gauge = fraction.split("/")
        percent = round(float(fuel_gauge[0]) / float(fuel_gauge[1]) * 100)
        return percent
    except (ZeroDivisionError, ValueError) as err:
        print(err)


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"

if __name__ == "__main__":
    main()