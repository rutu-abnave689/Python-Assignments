def ChkGreater(A,B):
    if(A>B):
        print("Greater number is : ",A)
    else:
        print("Greater number is :",B)

def main():
    A = (int(input("Enter first number: ")))
    B = (int(input("Enter second number: ")))

    ChkGreater(A,B)

if __name__=="__main__":
    main()
