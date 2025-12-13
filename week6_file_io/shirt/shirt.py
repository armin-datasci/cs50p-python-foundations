"""
program expects exactly two command-line arguments:

    in sys.argv[1], the name (or path) of a JPEG or PNG to read (i.e., open) as input
    in sys.argv[2], the name (or path) of a JPEG or PNG to write (i.e., save) as output

"""

import os
import sys
from PIL import Image, ImageOps # type: ignore

def main():
    if len(sys.argv) != 3:
        print("Usage: py shirt.py input output")
        if len(sys.argv) < 2:
            sys.exit("Too few command-line arguments")
        else:
            # len(sys.argv) > 2:
            sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    file_path = "E:/Routine/2- Data science track/0- CS50 Python/6- file IO/problem sets/shirt/"
    file_name = "shirt.png"
    shirt_file = file_path + file_name

    input_image = file_path + input_file
    output_image = file_path + output_file

    # File must be .png, .jpg, .jpeg
    check_extension(input_file, output_file, input_image)

    try: 
        image = Image.open(input_image)
    except FileNotFoundError as err:
        print(err)

    shirt = Image.open(shirt_file)

    image = ImageOps.fit(image=image,
                size = shirt.size,
                method=Image.BICUBIC,
                bleed = 0,
                centering = (0.5, 0.5)
                )

    # overlay the shirt.png with the input_image
    image.paste(shirt, (0, 0), shirt)

    image.save(
        output_image
    )

def check_extension(input_file, output_file, input_image):
    valid = (".png", ".jpg", ".jpeg")
    if not input_file.lower().endswith(valid):
        sys.exit("Input must be an image")
    if not output_file.lower().endswith(valid):
        sys.exit("Output must be an image")
    if input_file.lower().endswith(valid) != output_file.lower().endswith(valid):
        sys.exit("Input and output have different extensions")
    if not os.path.exists(input_image):
        sys.exit("Input does not exist")

if __name__ == '__main__':
    main()