import sys
from PIL import Image

# print the command line arguemnts
print(sys.argv[:])

# if sys.argv[1] != 'costume1.gif' or sys.argv[2] != 'costume2.gif':
#     print('Names of the files are incorrect!')
if len(sys.argv) < 3:
    raise SystemExit("Usage: python costumes.py img1.png img2.png ...")

images = [Image.open(arg) for arg in sys.argv[1:]]

images[0].save(
    "costumes.gif",
    save_all=True,
    append_images=images[1:],
    duration=200,
    loop=0,
)