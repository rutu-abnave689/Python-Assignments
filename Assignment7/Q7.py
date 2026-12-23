import Addition as add
def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = add.Summation(Value1,Value2)
    print("Addition is : ",Ans)
  

if __name__== "__main__":
    main()