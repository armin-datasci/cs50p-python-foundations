# def draft():
    # names = ['Armin', 'Arian', 'Arman']
    # print(names)
    # print(",".join(names))
    # str = "Adieu, adieu, to "
    # n = len(names)
    # i = 0
    # while i < n - 1:
    #     str += "".join(names[i]) + ', '
    #     i += 1
    # str += 'and ' + names[len(names)-1]
    # print(str)

    # names = ['Armin', 'Arian', 'Arman']
    # str = "Adieu, adieu, to "
    # n = len(names)
    # for i in range(n):
    #     if i < n - 1:
    #         str += "".join(names[i]) + ', '
    #     elif i == n - 1:
    #         str += 'and ' + names[n-1]
    # print(str)


def main():
    """
    prompts the user for names, one per line, until the user inputs control-d.
    Assume that the user will input at least one name.
    
    Then bid adieu to those names separating:
        two names with one 'and'
        three names with two commas and one 'and'
        and 𝑛 names with 𝑛 −1 commas and one 'and', as in the below:

    Adieu, adieu, to Liesl
    Adieu, adieu, to Liesl and Friedrich
    Adieu, adieu, to Liesl, Friedrich, and Louisa
    Adieu, adieu, to Liesl, Friedrich, Louisa, and Kurt
    Adieu, adieu, to Liesl, Friedrich, Louisa, Kurt, and Brigitta
    Adieu, adieu, to Liesl, Friedrich, Louisa, Kurt, Brigitta, and Marta
    Adieu, adieu, to Liesl, Friedrich, Louisa, Kurt, Brigitta, Marta, and Gretl

    """
    names = []
    while True:
        try:
            names.append((input("Name: ")))
        except EOFError:
            break

    if len(names) < 2:
        print("Adieu, adieu, to ", "".join(names))

    elif len(names) == 2:
        print(f"Adieu, adieu, to {"".join(names[0])} and {"".join(names[1])}")

    else:
        str = "Adieu, adieu, to "
        n = len(names)
        i = 0
        while i < n - 1:
            str += ''.join(names[i]) + ', '
            i += 1

        str += 'and ' + names[n - 1]
        print(str)

if __name__ == "__main__":
    main()