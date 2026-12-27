Multi = lambda A,B: A*B

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Ans = Multi(No1,No2)

    print(f"Multiplication of {No1} and {No2} is : ",Ans)

if __name__=="__main__":
    main()

