"""
prompts the user for an arithmetic expression
calculates and outputs the result as a floating-point value formatted to one decimal place.
assume that the user’s input will be formatted as x y z, with one space between x and y and one space between y and z, wherein:

    x is an integer
    y is +, -, *, or /
    z is an integer

"""

# Using if-elif-else conditional statements to run corresponding code blocks accordingly
# hint: You should follow x(int) y(op) z(int) format
math_exp = input("Expression: ").split()

if math_exp[1] == '+':
    print(float( int(math_exp[0]) + int(math_exp[2]) ))
elif math_exp[1] == '-':
    print(float( int(math_exp[0]) - int(math_exp[2]) ))
elif math_exp[1] == '*':
    print(float( int(math_exp[0]) * int(math_exp[2]) ))
elif math_exp[1] == '/':
    print(f'{float( int(math_exp[0]) / int(math_exp[2]) ):.1f}')
else: 
    print("This operator is not supperted here!")