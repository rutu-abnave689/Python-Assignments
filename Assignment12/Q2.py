def Factors(Num):
    for i in range(1, Num + 1):
        if Num % i == 0:
            print(i)


def main():
    Value1 = int(input("Enter a number: "))
    Factors(Value1)


if __name__ == "__main__":
    main()