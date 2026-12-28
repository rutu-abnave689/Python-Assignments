CheckLength = lambda Str: len(Str) > 5

def main():

    print("Enter how many strings:")
    Size = int(input())

    print("Enter strings:")

    Data = []

    for i in range(Size):
        Str = input()
        Data.append(Str)

    print("Input data:", Data)

    FData = list(filter(CheckLength, Data))

    print("Data after filter:", FData)


if __name__ == "__main__":
    main()