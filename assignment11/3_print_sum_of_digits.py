def main():
    num = int(input("Enter a number: "))
    n = abs(num)
    digit_sum = 0

    while n > 0:
        digit_sum += n % 10  
        n //= 10 

    print(f"Sum of digits: {digit_sum}")

if __name__ == "__main__":
    main()