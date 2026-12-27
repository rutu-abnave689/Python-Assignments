CheckEven = lambda No : True if (No % 2 == 0) else False 

def main():
    Value = int(input("Enter a number : "))
    
    Ans = CheckEven(Value)

    print("Number is even: ",Ans)

if __name__=="__main__":
    main()
