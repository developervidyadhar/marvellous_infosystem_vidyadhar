def main():
    number = int(input("Enter a number: "))
    binary_equivalent = bin(number)[2:] 
    print("Binary equivalent of", number, "is:", binary_equivalent)

if __name__ == "__main__":
    main()