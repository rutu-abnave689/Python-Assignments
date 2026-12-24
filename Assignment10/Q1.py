def MultiplicationTable(Value):
    for i in range(1,11,1):
        print(Value*i)


def main():
    Num = int(input("Enter a number : "))

    MultiplicationTable(Num)

if __name__ == "__main__":
    main()