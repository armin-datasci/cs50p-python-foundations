"""
prompts the user for the answer to the Great Question of Life, the Universe and Everything
outputting Yes if the user inputs 42 or (case-insensitively) forty-two or forty two.
otherwise output No.
"""

answer = input("What's the Universe of Everything? ")
if answer == '42' or answer == 'forty-two' or answer == 'forty two':
    print("Yes")
else:
    print("No")