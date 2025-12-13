def main():
    greeting = input("Greetings... ")
    print(value(greeting))


def value(greet):
    if greet.startswith("hello"):
        return f"$0"
    elif greet.startswith('h'):
        return f"$20"
    else:
        return f"$100"


if __name__ == "__main__":
    main()