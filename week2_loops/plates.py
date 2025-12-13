def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    """
        “All vanity plates must start with at least two letters.”
        “Length of vanity plates may contain a maximum of 6 characters (letters or numbers) and a minimum of 2 characters.”
        “Numbers cannot be used in the middle of a plate; they must come at the end.
        For example, AAA222 would be an acceptable… vanity plate; AAA22A would not be acceptable. The first number used cannot be a ‘0’.”
        “No periods, spaces, or punctuation marks are allowed.”
    """

    punctuation_list = '.,:;?!'
    if s[:2].isalpha() and 2 <= len(s) <= 6:
        for char in s:
            # Check punctuations
            if char in punctuation_list:
                return False
            
            # Check whether plate ends in digits
            elif char.isdigit() and s[-1].isalpha():
                return False
            
            # Check whether plate contains '0' in the middle
            elif char =='0' and char != s[-1]:
                return False
            
            continue

        return True
    
    else:
        # print("s0")
        return False

main()