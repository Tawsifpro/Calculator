# acppy1
def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    if num2 == 0:
        return "Error! Division by zero."
    return num1 / num2

def calculator():
    print("Welcome to the Basic Calculator!")
    print("Operations available:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    while True:
        # Get user input
        choice = input("Enter operation number (1/2/3/4/5): ")

        # Check if user wants to exit
        if choice == '5':
            print("Thank you for using the calculator. Goodbye!")
            break

        # Validate operation choice
        if choice not in ['1', '2', '3', '4']:
            print("Invalid input. Please enter a number between 1 and 5.")
            continue

        # Get numbers
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        # Perform calculation based on user choice
        if choice == '1':
            result = (num1 + num2)
            print(f"Result: {num1} + {num2} = {result}")
        elif choice == '2':
            result = (num1 - num2)
            print(f"Result: {num1} - {num2} = {result}")
        elif choice == '3':
            result = (num1 * num2)
            print(f"Result: {num1} * {num2} = {result}")
        elif choice == '4':
            result = divide(num1, num2)
            print(f"Result: {num1} / {num2} = {result}")

# Start the calculator
calculator()