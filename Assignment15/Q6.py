from functools import reduce

Min = lambda No1, No2: No1 if No1 < No2 else No2

def main():

    print("Enter how many elements:")
    Size = int(input())

    print("Enter numbers:")

    Data = []

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Input data:", Data)

    Result = reduce(Min, Data)

    print("Minimum element:", Result)


if __name__ == "__main__":
    main()