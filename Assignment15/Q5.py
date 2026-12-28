from functools import reduce

Max = lambda No1, No2: No1 if No1 > No2 else No2

def main():
    Data = []

    print("Enter how many elements:")
    Size = int(input())

    print("Enter numbers:")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Input data:", Data)

    Result = reduce(Max, Data)

    print("Maximum element:", Result)

if __name__ == "__main__":
    main()