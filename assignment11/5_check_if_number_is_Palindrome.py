def main():
    num = int(input("Enter a number: "))
    
    if num < 0:
        print("Number is not a palindrome.")
    else:
        s = str(num)
        if s == s[::-1]:
            print("Number is a palindrome.")
        else:
            print("Number is not a palindrome.")

if __name__ == "__main__":
    main()
            