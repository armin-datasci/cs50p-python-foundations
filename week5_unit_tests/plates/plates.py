def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


## Checks constraints
def is_valid(s):
    punctuation_list = '.,:;?!'
    if 2 <= len(s) <= 6 and s[:2].isalpha():
        # print("s1")
        for char in s:
            # Check punctuations
            if char in punctuation_list:
                return False
            
            # Check if plate does not end in digits
            elif char.isdigit() and s[-1].isalpha():
                # print("s2")
                return False
            
            # Check if plate contains '0' in middle
            elif char =='0' and char != s[-1]:
                # print("s3")
                return False
            
            continue

        return True
    
    else:
        # print("s0")
        return False

if __name__ == "__main__":
    main()