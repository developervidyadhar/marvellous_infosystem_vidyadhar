def SquareNumber(num):
    square = num * num
    return square

def main():
    num = int(input("Enter a number: "))
    result = SquareNumber(num)

    print(result)


if __name__ == "__main__":
    main()