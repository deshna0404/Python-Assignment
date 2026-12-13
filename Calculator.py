# Function to perform addition
def add(a, b):
    print("Addition =", a + b)

# Function to perform subtraction
def subtract(a, b):
    print("Subtraction =", a - b)

# Function to perform multiplication
def multiply(a, b):
    print("Multiplication =", a * b)

# Function to perform division
def divide(a, b):
    if b != 0:
        print("Division =", a / b)
    else:
        print("Division by zero is not possible")

# user input
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Display the calculator menu repeatedly
while True:
    print("\n--- SIMPLE CALCULATOR ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    # Accept the user's choice
    choice = int(input("Enter your choice: "))

    # Perform the arithmetic operation 
    if choice == 1:
        add(a, b)

    elif choice == 2:
        subtract(a, b)

    elif choice == 3:
        multiply(a, b)

    elif choice == 4:
        divide(a, b)

    # Exit the calculator
    elif choice == 5:
        print("Exiting calculator...")
        break

    # for invalid choices
    else:
        print(f"{choice} is an invalid option!")
