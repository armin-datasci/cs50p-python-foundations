"""
prompts the user for a str of text
outputs that same text but with all vowels (A, E, I, O, and U) omitted whether inputted in uppercase or lowercase.
"""

text = input("Input: ")
str = ''
vowels = ['a', 'A', 'e', 'E', 'i', 'I', 'o', 'O', 'u', 'U']
for char in text:
    if char not in vowels:
        str += char

print(f"output: {str}")