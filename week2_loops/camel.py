"""
prompts the user for the name of a variable in camel case
outputs the corresponding name in snake case.

assume that the user’s input will indeed be in camel case.
"""

def camel_to_snake(name):
    snake_case = ''
    for char in name:
        if char.isupper():
            snake_case += '_' + char.lower()
        else:
            snake_case += char
    return snake_case

def main():
    camel = input("camelCase: ")
    print(f"snake_case: {camel_to_snake(camel)}")

main()