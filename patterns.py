# Program to print multiplication tables from 1 to 10

# Outer loop
for i in range(1, 11):

    # Inner loop for multiplication table
    for j in range(1, 11):

        pro = i * j

        # Print the product in a neat grid
        print(f"{pro:4}", end=" ")

    # Move to the next line
    print()