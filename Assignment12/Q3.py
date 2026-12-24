def Addition(No1,No2):
    Result = 0
    Result = No1 + No2
    return Result

def Subtraction(No1,No2):
    Result = 0
    Result = No1 - No2
    return Result

def Multiplication(No1,No2):
    Result = 0
    Result = No1 * No2
    return Result

def Division(No1,No2):
    Result = 0
    Result = No1 / No2
    return Result

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Add = Addition(Value1,Value2)
    print("Addition is : ",Add)

    Sub = Subtraction(Value1,Value2)
    print("Addition is : ",Sub)

    Mult = Multiplication(Value1,Value2)
    print("Addition is : ",Mult)

    Div = Division(Value1,Value2)
    print("Addition is : ",Div)

if __name__== "__main__":
    main()