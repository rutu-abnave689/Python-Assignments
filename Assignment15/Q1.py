square = lambda No: No * No

def main():

    print("Enter how many elements : ")
    Size = int(input())

    print("Enter numbers : ")

    Data = []
    
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Input Data : ",Data)

    MData = list(map(square,Data))

    print("Data after map : ",MData)

if __name__=="__main__":
    main()