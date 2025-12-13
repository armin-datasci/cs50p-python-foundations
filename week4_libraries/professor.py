import random

def main():
    """
    1- Prompt the user for a level, 𝑛
        If the user does not input 1, 2, or 3, the program should prompt again.

    2- Randomly generate ten (10) math problems formatted as X + Y = , wherein each of X and Y is a non-negative integer with 𝑛
        digits. No need to support operations other than addition (+).

    Note:
    The order in which you generate x and y matters.
    Your program should generate random numbers in x, y pairs to simulate generating one math question at a time
    (e.g., x0 with y0, x1 with y1, and so on).

    3- Prompt the user to solve each of those problems.
        If an answer is not correct (or not even a number):
            the program should output EEE and prompt the user again, allowing the user up to three tries in total for that problem.

        If the user has still not answered correctly after three tries:
            the program should output the correct answer.

        The program should ultimately output the user’s score: the number of correct answers out of 10.

    Structure your program as follows, wherein get_level prompts (and, if need be, re-prompts)
    the user for a level and returns 1, 2, or 3, and generate_integer returns a single randomly generated non-negative integer
    with level digits or raises a ValueError if level is not 1, 2, or 3:
    """

    n_digit = get_level()
    print("Score (out of 10): ", generate_integer(n_digit))

def get_level():
    '''
    retruns the level (n) for the x and y consisting of n digits
    '''
    while True:
        try:
            n = int(input("Level: "))
        except ValueError:
            print("Invalid input for int()")
        else:
            if n < 0:
                pass
            elif n > 3:
                pass
            else:
                return n


def generate_integer(level):
    """
    Generates 10 (i:0 to 9) math questions: x0 + y0 = ?
    level: the number of x and y digits
    """

    if level == 1:
        interval = 9
    elif level == 2:
        interval = 99
    else:
        interval = 999

    x, y = [], []
    x = [random.randint(1, interval) for _ in range(10)]
    y = [random.randint(1, interval) for _ in range(10)]
    
    score = 0
    for i in range(10):
        num_tries = 1
        while num_tries <= 3:
            try:
                answer = int(input(f"{x[i]} + {y[i]} = "))
            except ValueError:
                print("Invalid input for int()")
                continue
            else:
                if answer != x[i] + y[i]:
                    if num_tries < 3:
                        print("EEE")
                    elif num_tries + 1 > 3:
                        print(f"correct answer: {x[i] + y[i]}")
                        break
                else:
                    print("That's correct!")
                    score += 1
                    break
                num_tries += 1

    return score
            

if __name__ == "__main__":
    main()