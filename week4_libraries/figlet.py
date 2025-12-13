"""
FIGlet, named after Frank, Ian, and Glen’s letters, is a program from the early 1990s for making large letters out of ordinary text,
a form of ASCII art: "https://www.figlet.org/examples.html"

program expects that:

    Providing zero or two command-line arguments:
        Zero if the user would like to output text in a random font.
        Two if the user would like to output text in a specific font, in which case the first of the two should be -f or --font, and the second of the two should be the name of the font.
    Prompts the user for a str of text.
    Outputs that text in the desired font.

If the user provides two command-line arguments and the first is not -f or --font or the second is not the name of a font
the program should exit via sys.exit with an error message.
"""

import pyfiglet as figlet # type: ignore
import sys

# Get all fonts
valid_fonts = figlet.FigletFont.getFonts()

# Check whether user has provided right arguments
if (len(sys.argv) >= 2) and ( (sys.argv[1]) not in ['-f', '--font'] or (sys.argv[2]) not in valid_fonts ):
    sys.exit(print("Invalid usage"))

else:
    # No comamand-line arguments provided
    input = (input("input: "))
    if len(sys.argv) < 2:
        print("output: ")
        figlet.print_figlet(input)

    # Two commnad-line arguments provided
    elif len(sys.argv) >= 2:
        print("output: ")
        font = sys.argv[2]
        print(figlet.figlet_format(input, font))