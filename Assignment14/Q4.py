Min = lambda Value1,Value2 : Value1 if Value1 < Value2 else Value2  

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = Min(Value1,Value2)

    print("Minimum number is : ",Ans)

if __name__=="__main__":
    main()

