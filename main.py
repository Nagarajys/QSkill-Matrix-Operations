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
                    value = float(input(f"Enter a value[{i +1}] [{j +1}]:"))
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


def add_matrices(A, B):
    if A.shape != B.shape:
        print("Addition  is not posssible , Matrices must have same shape")
        return
    result = np.add(A, B)
    print("\n Addition result")
    print(result)


add_matrices(A, B)


def subtract_matrices(A, B):
    if A.shape != B.shape:
        print("Subtraction is not posssible , Matrices must have same shape")
        return
    result = np.subtract(A, B)
    print("\n Subtraction result")
    print(result)


subtract_matrices(A, B)


def multiply_matrices(A, B):
    if A.shape[1] != B.shape[0]:
        print("Multiplication is not possible!")
        return
    result = np.matmul(A, B)
    print("\n Multiplication result")
    print(result)


multiply_matrices(A, B)


def transpose_matrix(A):
    result = A.T

    print("\n Transpose result")
    print(result)


transpose_matrix(A)


def Determinant_matrix(A):
    if A.shape[0] != A.shape[1]:
        print("Determinant is possible only for square matrices!")
        return
    result = np.linalg.det(A)
    print("\n Determinant result")
    print(round(result))


Determinant_matrix(A)
