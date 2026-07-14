# nested_while_loop_assignment.py

"""
Purpose:
This program demonstrates the use of nested while loops in Python.
The outer while loop controls the number of rows, while the inner
while loop prints ascending numbers in each row.
"""

# Take input from the user
try:
    rows = int(input("Enter the number of rows: "))

    if rows <= 0:
        print("Error: Please enter a positive integer.")

    else:
        row = 1

        # Outer while loop
        while row <= rows:

            column = 1

            # Inner while loop
            while column <= row:
                print(column, end=" ")
                column += 1

            print()  # Move to the next line
            row += 1

except ValueError:
    print("Invalid input! Please enter a valid integer.")
