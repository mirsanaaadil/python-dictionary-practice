def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    else:
        return a / b
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
opr = input("Enter operation: ")
if opr == "addition":
    result = add(num1, num2)
    print("result:", result)

elif opr == "subtraction":
    result = subtract(num1, num2)
    print("result:", result)

elif opr == "multiplication":
    result = multiply(num1, num2)
    print("result:", result)

elif opr == "division":
    result = divide(num1, num2)
    print("result:", result)

else:
    print("Invalid operation selected.")
