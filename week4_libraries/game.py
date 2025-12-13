import random


def main():
    """
    1. Prompts the user for a level, 𝑛
        If the user does not input a positive integer, the program should prompt again.

    2. Randomly generates an integer between 1 and 𝑛 inclusive, using the random module.

    3. Prompts the user to guess that integer. If the guess is not a positive integer, the program should prompt the user again:

        If the guess is smaller than that integer, the program should output Too small! and prompt the user again.
        If the guess is larger than that integer, the program should output Too large! and prompt the user again.
        If the guess is the same as that integer, the program should output Just right! and exit.

    """
    while True:
        try:
            n = int(input("Level: "))
            number = random.randint(1, n)
        except ValueError:
            # print("Invalid argument for int()")
            pass
        else:
            guess = int(input("Guess: "))
            while guess != number:
                if guess < number:
                    print("Too small!")
                elif guess > number:
                    print("Too large!")
                guess = int(input("Guess: "))

            print("Just right!")
            break

if __name__ == "__main__":
    main()