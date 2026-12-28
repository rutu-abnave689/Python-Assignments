CheckEven = lambda No: (No % 2 == 0)

def main():
   
    print("Enter how many elements:")
    Size = int(input())

    print("Enter numbers:")

    Data = []

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Input data:", Data)

    FData = list(filter(CheckEven, Data))

    print("Data after filter:", FData)


if __name__ == "__main__":
    main()