def Prime(Num):
    Count = 0 

    for i in range(1,Num + 1):
        if (Num%i == 0):
            Count= Count + 1

    if(Count == 2):
        print("Number is Prime")

    else:
        print("Number is NOT Prime")

def main():
    Value = int(input("Enter a number : "))
    Prime(Value)


if __name__=="__main__":
    main()
