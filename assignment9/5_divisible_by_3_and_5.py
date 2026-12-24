def CheckIfDivisible(num):
    if num % 3 == 0 and num % 5 == 0:
        return True
    else:
        return False

def main():
    num = int(input("Enter a number: "))
    if CheckIfDivisible(num):
        print(f"{num} is divisible by both 3 and 5.")
    else:
        print(f"{num} is not divisible by both 3 and 5.")

if __name__ == "__main__":
    main()