def main():
    num = int(input("Enter a number: "))

    sign = -1 if num < 0 else 1
    reversed_num = sign * int(str(abs(num))[::-1])

    print(reversed_num)


if __name__ == "__main__":
    main()