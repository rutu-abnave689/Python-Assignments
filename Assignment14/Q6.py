CheckOdd = lambda No : True if (No % 2 != 0) else False 

def main():
    Value = int(input("Enter a number : "))
    
    Ans = CheckOdd(Value)

    print("Number is odd: ",Ans)

if __name__=="__main__":
    main()
