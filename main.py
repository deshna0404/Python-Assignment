# Main program to use the mymath module

# Import the module
import mymath

# Display the menu
print("--- MATHEMATICAL OPERATIONS ---")
print("1.To Find Factorial")
print("2. To Check For Prime Number")
print("3. To Reverse A Number")

# Accept user's choice
choice = int(input("Enter your choice: "))

# Perform the selected operation
if choice == 1:
    n = int(input("Enter a number: "))
    print("Factorial =", mymath.factorial(n))

elif choice == 2:
    n = int(input("Enter a number: "))
    if mymath.is_prime(n):
        print(n, "is a Prime Number")
    else:
        print(n, "is not a Prime Number")

elif choice == 3:
    n = int(input("Enter a number: "))
    print("Reverse Number =", mymath.reverse_number(n))

else:
    print(f"{choice} is an invalid choice!")