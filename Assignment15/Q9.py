from functools import reduce

Multiplication = lambda No1, No2: No1 * No2

def main():

    print("Enter how many elements:")
    Size = int(input())

    print("Enter numbers:")
    
    Data = []

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Input data:", Data)

    Result = reduce(Multiplication, Data)

    print("Product of all elements:", Result)


if __name__ == "__main__":
    main()