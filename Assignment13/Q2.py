def CircleArea(Radius):
    Result = 0

    Result = 3.14 * Radius * Radius
    
    return Result

def main():
    Radius = float(input("Enter radius of circle: "))

    Ans = CircleArea(Radius)

    print("Area of circle is:", Ans)

if __name__ == "__main__":
    main()