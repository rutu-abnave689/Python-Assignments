def Palindrome(No):
    Ans = No
    Rev = 0

    while No > 0:
        Rem = No % 10
        Rev = Rev * 10 + Rem
        No = No // 10

    if Ans == Rev:
        print("Number is Palindrome")
    else:
        print("Number is not Palindrome")


def main():
    Value = int(input("Enter a number: "))
    Palindrome(Value)


if __name__ == "__main__":
    main()