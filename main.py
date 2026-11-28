try:
    a = float(input("Enter the first number : "))
    b = float(input("Enter the second number : "))

    print("What kind of operation do you want to perform. \nPress + for addition. \nPress - for substraction. \nPress * for multiplication. \nPress / for divide.")

    o = input("Enter the operation : ")
    match o:
        case "+":
            print(f"The result is : {a + b}")
        case "-":
            print(f"The result is : {a - b}")
        case "*":
            print(f"The result is : {a * b}")
        case "/":
            print(f"The result is : {a / b}")
        case _:
            print("This is a invalid operation")

except ValueError:
    print("Please enter valid numbers.")

except ZeroDivisionError:
    print("Cannot divide by zero.")
