def ChkPerfect(No):
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if Sum == No:
        return True
    else:
        return False


def main():
    Value = int(input("Enter a number: "))

    Ans = ChkPerfect(Value)

    if Ans == True:
        print(Value, "is a Perfect Number")
    else:
        print(Value, "is not a Perfect Number")


if __name__ == "__main__":
    main()