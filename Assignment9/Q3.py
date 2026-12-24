def Square(Num):
    squ = Num * Num
    print("Squre of number is  : ",squ)

def main():
    Value = int(input("Enter a number : "))
    Square(Value)

if __name__=="__main__":
    main()