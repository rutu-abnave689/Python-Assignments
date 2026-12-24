def Factorial(Value):
    F = 1
    for i in range(1,Value+1):
        F = F * i
    print("Factorial is : ",F)

def main():
    No = int(input("Enter a number : "))

    Factorial(No)

if __name__=="__main__":
    main()