def Cube(number):
    return number * number * number

def main():
    num = int(input("Enter a number: "))
    result = Cube(num)

    print(result)

if __name__ == "__main__":
    main()