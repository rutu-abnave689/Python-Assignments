def ChkDivisible(Num):
    if(Num%3 == 0 and Num%5 == 0):
        print("Number is divisible by 3 and 5")
    else:
        print("Number is not divisible by 3 and 5")

def main():

    Value = int(input("Enter a number : "))

    ChkDivisible(Value)

if __name__=="__main__":
    main()