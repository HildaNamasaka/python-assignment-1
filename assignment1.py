
number1 = float(input("Enter your first number: "))


number2 = float(input("Enter your second number: "))

operation = input("Enter the operation you want to do (+, -, *, or /): ")

if operation == '+':
    result = number1 + number2
    print(f"{number1} + {number2} = {result}")


elif operation == '-':
    result = number1 - number2
    print(f"{number1} - {number2} = {result}")

elif operation == '*':
    result = number1 * number2
    print(f"{number1} * {number2} = {result}")


elif operation == '/':
    if number2 != 0: 
        result = number1 / number2
        print(f"{number1} / {number2} = {result}")
    else:
        print("Error: You can't divide by zero!")
else:
    print("Sorry, that's not a valid operation. Please use +, -, *, or /.")


