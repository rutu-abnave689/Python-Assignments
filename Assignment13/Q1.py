def RectangleArea(No1, No2):
    Result = 0

    Result = No1 * No2

    return Result


def main():
    Length = int(input("Enter length of rectangle: "))
    Width = int(input("Enter width of rectangle: "))

    Ans = RectangleArea(Length, Width)

    print("Area of rectangle is:", Ans)

if __name__ == "__main__":
    main()