import numpy as np


class MatrixOperation:

    def __init__(self):
        print("Matrix Operations Tool Initialized!")

    def get_matrix(self, name):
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

    def add_matrices(self, A, B):
        if A.shape != B.shape:
            print("Addition  is not posssible , Matrices must have same shape")
            return
        result = np.add(A, B)
        print("\n Addition result")
        print(result)

    def subtract_matrices(self, A, B):
        if A.shape != B.shape:
            print("Subtraction is not posssible , Matrices must have same shape")
            return
        result = np.subtract(A, B)
        print("\n Subtraction result")
        print(result)

    def multiply_matrices(self, A, B):
        if A.shape[1] != B.shape[0]:
            print("Multiplication is not possible!")
            return
        result = np.matmul(A, B)
        print("\n Multiplication result")
        print(result)

    def transpose_matrix(self, A):
        result = A.T

        print("\n Transpose result")
        print(result)

    def determinant_matrix(self, A):
        if A.shape[0] != A.shape[1]:
            print("Determinant is possible only for square matrices!")
            return
        result = np.linalg.det(A)
        print("\n Determinant result")
        print(round(result, 2))


matrix_tool = MatrixOperation()


def main():
    while True:
        print("\n=========MATRIX OPERATION TOOL=========")
        print("1.ADDITION")
        print("2.SUBTRACTION")
        print("3.MULTIPLICATION")
        print("4.TRANSPOSE")
        print("5.DETERMINANT")
        print("6.EXIT")

        choice = input("ENTER YOUR CHOICE:")

        match choice:
            case "1":
                A = matrix_tool.get_matrix("A")
                B = matrix_tool.get_matrix("B")
                matrix_tool.add_matrices(A, B)
            case "2":
                A = matrix_tool.get_matrix("A")
                B = matrix_tool.get_matrix("B")
                matrix_tool.subtract_matrices(A, B)
            case "3":
                A = matrix_tool.get_matrix("A")
                B = matrix_tool.get_matrix("B")
                matrix_tool.multiply_matrices(A, B)
            case "4":
                A = matrix_tool.get_matrix("A")
                matrix_tool.transpose_matrix(A)
            case "5":
                A = matrix_tool.get_matrix("A")
                matrix_tool.determinant_matrix(A)
            case "6":
                print("Thank you for using matrix operation tool!")
                break
            case _:
                print("Invalid choice! Please select 1-6")


if __name__ == "__main__":
    main()
