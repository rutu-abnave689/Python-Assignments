def Binary(No):
    Binary = ""

    while No > 0:
        Rem = No % 2
        Binary = str(Rem) + Binary
        No = No // 2

    print("Binary equivalent is:", Binary)


def main():
    No = int(input("Enter a number: "))
    Binary(No)


if __name__ == "__main__":
    main()