def main():
    char = input("Enter a character: ")

    if len(char) != 1:
        print("Please enter a single character.")
        return

    if char.lower() in 'aeiou':
        print("Entered character is a vowel.")
    else:
        print("Entered character is a consonant.")

if __name__ == "__main__":
    main()