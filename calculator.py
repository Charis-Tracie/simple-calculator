# Basic Caculator

# Get user input
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operation = input("Enter the operation (+, -, *, /): ")

# Use a dictionary to match operations
operations = {
    "+": num1 + num2,
    "-": num1 - num2,
    "*": num1 * num2,
    "/": num1 / num2 if num2 != 0 else "Error: Cannot divide by zero"
}

# Show result
if operation in operations:
    print(f"{num1} {operation} {num2} = {operations[operation]}")
else:
    print("Invalid operation.")
