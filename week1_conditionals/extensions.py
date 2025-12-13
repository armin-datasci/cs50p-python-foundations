"""
prompts the user for the name of a file
outputs that file’s media type if the file’s name ends, case-insensitively, in any of these suffixes:
.gif
.jpg
.jpeg
.png
.pdf
.txt
.zip
"""

x = input("What's the file's extension? ")

if x == ".gif":
    print("Graphic Interchange Format: image/gif")
elif x == ".jpg" or x == ".jpeg":
    print("JPEG images: image/jpeg")
elif x == ".png":
    print("Portable Network Graphics: image/png")
elif x == ".pdf":
    print("Adobe Portable Document Format: application/pdf")
elif x == ".txt":
    print("Text, (generally ASCII or ISO 8859-n): text/plain")
elif x == ".zip":
    print("ZIP archive: application/zip") 