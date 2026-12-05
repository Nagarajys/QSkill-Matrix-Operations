import numpy as np


def get_matrix(name):
    print(f"\n Enter details of matrix {name}")
    while True:
        try:
            rows = int(input("Enter a number of rows:"))
            coloums = int(input("Enter a number of coloums:"))

            if rows <= 0 or coloums <= 0:
                print("Rows or Coloums must be positive! ")
                continue
            break
        except ValueError:
            print("Please enter an  valid integers!")
    matrix = []
    for i in range(rows):
        row = []
        for j in range(coloums):
            while True:
                try:
                    value = float(int(input(f"Enter a value[{i +1}] [{j +1}]:")))
                    row.append(value)
                    break
                except ValueError:
                    print("Please enter an valid integer!")
        matrix.append(row)
    return np.array(matrix)


A = get_matrix("A")
print("\nYour Matrix:")
print(A)
print("Shape:", A.shape)

B = get_matrix("B")
print("\nYour Matrix:")
print(B)
print("Shape:", B.shape)
