def convert(text):

    # Replace happy or sad faces to their corresponding emojies
    # Using function composition without conditional statements
    # Test case-1: hello :) -> hello 🙂
    # Test case-2: goodbye :( -> goodbye 🙁
    text = text.replace(":)", "🙂").replace(":(", "🙁")
    return text

def main():
    user_text = input("")
    result = convert(user_text)
    print(result)

if __name__ == "__main__":
    main()