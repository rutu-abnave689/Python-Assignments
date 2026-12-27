CheckDivisible = lambda No : True if (No % 5 == 0) else False 

def main():
    Value = int(input("Enter a number : "))
    
    Ans = CheckDivisible(Value)

    print("Number is divisible by 5 : ",Ans)

if __name__=="__main__":
    main()
