def Mult(Var1, Var2):
    Ans = Var1 * Var2
    return Ans

if __name__ == "__main__":
    Num1 = int(input("Enter First Number: "))
    Num2 = int(input("Enter Second Number: "))

    Result = Mult(Num1, Num2)
    print("Result is: ", Result)