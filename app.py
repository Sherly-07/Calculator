while True:
    a = int(input("Enter first number: "))
    operator = input("Enter the operator (+, -, *, /): ")
    b = int(input("Enter second number: "))

    if (operator == "+"):
        print(a + b)
    elif (operator == "-"):
        print(a - b)
    elif (operator == "*"):
        print(a * b)
    elif (operator == "/"):
        if b == 0:
            print("Cannot divide by zero")
        else:
            print(a // b)

