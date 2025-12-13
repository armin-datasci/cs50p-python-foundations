def main():
    text = input("Insert a text: ")
    print(shorten(text))

def shorten(word):
    vowels = ['a', 'A', 'e', 'E', 'i', 'I', 'o', 'O', 'u', 'U']

    str = ''
    for char in word:
        if char not in vowels:
            str += char
    return str

if __name__ == "__main__":
    main()