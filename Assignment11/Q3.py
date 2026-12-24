def DigitSum(Num):
    S = 0

    while(Num>0):
        R = Num % 10    #--> To get Last digit
        S = S + R   #--> adds the digit to the total
        Num = Num // 10 #--> To remove last digit

    print("Sum of Digits is ", S)

def main():
    Value = int(input("Enter a number : "))
    DigitSum(Value)

if __name__=="__main__":
    main()