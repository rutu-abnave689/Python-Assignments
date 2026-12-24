def Reverse(No):
    Ans = 0

    while No > 0:
        Rem = No % 10
        Ans = Ans * 10 + Rem
        No = No // 10

    print("Reverse number is:", Ans)


def main():
    Value = int(input("Enter a number: "))
    Reverse(Value)


if __name__ == "__main__":
    main()