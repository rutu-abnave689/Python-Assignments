def DigitCount(Num):

    Digit = len(str(Num))   #---> str(Num) --> integer to string

    print("Count of digits is is : ",Digit)

def main():
    Value = int(input("Enter a number : "))
    DigitCount(Value)

if __name__=="__main__":
    main()