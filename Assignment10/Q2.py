def Sum(Value):
    S = 0
    for i in range(1,Value + 1):

        S = S + i

    print("Sum of natural numbers is : ",S)


def main():
    No = int(input("Enter a number : "))

    Sum(No)

if __name__ == "__main__":
    main()