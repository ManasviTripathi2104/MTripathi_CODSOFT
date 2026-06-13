def calculator():
    print("--- Simple Calculator ---")
    
    # 1. Prompt the user for two numbers
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Error: Invalid input. Please enter numerical values.")
        return

    # 2. Prompt the user for an operation choice
    print("\nAvailable Operations:")
    print(" + : Addition")
    print(" - : Subtraction")
    print(" * : Multiplication")
    print(" / : Division")
    operation = input("Enter the operation symbol (+, -, *, /): ").strip()

    # 3. Perform the calculation and display the result
    if operation == '+':
        result = num1 + num2
        print(f"\nResult: {num1} + {num2} = {result}")
    elif operation == '-':
        result = num1 - num2
        print(f"\nResult: {num1} - {num2} = {result}")
    elif operation == '*':
        result = num1 * num2
        print(f"\nResult: {num1} * {num2} = {result}")
    elif operation == '/':
        # Edge case: Handle division by zero errorlessly
        if num2 == 0:
            print("\nError: Division by zero is not allowed.")
        else:
            result = num1 / num2
            print(f"\nResult: {num1} / {num2} = {result}")
    else:
        print("\nError: Invalid operation choice selected.")

# Run the calculator
if __name__ == "__main__":
    calculator()
