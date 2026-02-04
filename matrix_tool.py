import numpy as np

def input_matrix(name):
    rows = int(input(f"Enter number of rows for Matrix {name}: "))
    cols = int(input(f"Enter number of columns for Matrix {name}: "))
    print(f"Enter elements for Matrix {name} row-wise:")
    matrix = []

    for i in range(rows):
        row = list(map(int, input().split()))
        matrix.append(row)

    return np.array(matrix)

# Input matrices
A = input_matrix("A")
B = input_matrix("B")

print("\nMatrix A:\n", A)
print("Matrix B:\n", B)

# Addition & Subtraction
if A.shape == B.shape:
    print("\nAddition (A + B):\n", A + B)
    print("\nSubtraction (A - B):\n", A - B)
else:
    print("\nAddition and Subtraction not possible (dimension mismatch)")

# Multiplication
if A.shape[1] == B.shape[0]:
    print("\nMultiplication (A x B):\n", np.dot(A, B))
else:
    print("\nMultiplication not possible (invalid dimensions)")

# Transpose
print("\nTranspose of Matrix A:\n", A.T)
print("Transpose of Matrix B:\n", B.T)

# Determinant
if A.shape[0] == A.shape[1]:
    print("\nDeterminant of Matrix A:", np.linalg.det(A))
else:
    print("\nDeterminant not possible for Matrix A (not square)")
