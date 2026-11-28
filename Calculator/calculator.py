def calculate(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Cannot divide by zero"
        return a / b
    elif operator == "%":
        if b == 0:
            return "Cannot divide by zero"
        return a % b
    else:
        return "Invalid operator"


print("===== SIMPLE CALCULATOR =====")
print("+  -  *  /  %")

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    operator = input("Choose operation: ")

    result = calculate(num1, num2, operator)
    print("Result:", result)

except ValueError:
    print("Please enter valid numbers.")
