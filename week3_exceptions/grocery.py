def main():
    items = shopping()
    for item in sorted(items):
        print(f"{items[item]} {item.upper()}")

def shopping():
    grocery_list = {}
    while True:
        try:
            # Enter the item you need:
            item = input("")
        except EOFError as err:
            print(err)
            break
        else:
            if item not in grocery_list:
                grocery_list[item] = 1
            else:
                grocery_list[item] += 1
    return grocery_list

if __name__ == "__main__":
    main()