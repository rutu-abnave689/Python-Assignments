def ManyReverse(No):
    for i in range(No, 0, -1):
        print(i)

def main():
    Value = int(input("Enter a number: "))

    ManyReverse(Value)

if __name__ == "__main__":
    main()