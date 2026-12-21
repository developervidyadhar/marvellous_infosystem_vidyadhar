def Sum(Value1, Value2):
    Answer = Value1 + Value2
    return Answer

if __name__ == "__main__":
    Num1 = int(input("Enter First Number: "))
    Num2 = int(input("Enter Second Number: "))

    Calculation = Sum(Num1, Num2)
    print("Sum of both numbers: ", Calculation)