#CramersRule.py


"""This program uses Cramer's Rule to find the solution of a system of three
linear equations in three variables. The program will give either the unique
 solution to the equations or specify that there is not a solution."""
 

print("This program uses Cramer's Rule to solve a linear system. \n Enter each of 3 linear equations as four integers separated by space. \n For example, x-2y+3z=4 should be entered as 1 -2 3 4.")

row00, row01, row02, row03 = input("Enter equation 1: ").split()
row10, row11, row12, row13 = input("Enter equation 2: ").split()
row20, row21, row22, row23 = input("Enter equation 3: ").split()

row00 = float(row00)
row01 = float(row01)
row02 = float(row02)
row03 = float(row03)

row10 = float(row10)
row11 = float(row11)
row12 = float(row12)
row13 = float(row13)

row20 = float(row20)
row21 = float(row21)
row22 = float(row22)
row23 = float(row23)


matrix = [[row00, row01, row02, row03],
          [row10, row11, row12, row13],
          [row20, row21, row22, row23]]

x = [[row03, row01, row02],
     [row13, row11, row12],
     [row23, row21, row22]]

y = [[row00, row03, row02],
     [row10, row13, row12],
     [row20, row23, row22]]

z = [[row00, row01, row03],
     [row10, row11, row13],
     [row20, row21, row23]]




def det3(matrix):
    det = ((matrix[0][0] * ((matrix[1][1] * matrix[2][2])) - (matrix[1][2] * matrix[2][1])) - (matrix[0][1] * ((matrix[1][0] * matrix[2][2]) - (matrix[1][2] * matrix[2][0]))) + (matrix[0][2] * (matrix[1][0] * matrix[2][1]) - (matrix[1][1] * matrix[2][0])))
    return det

detmatrix = det3(matrix)

if detmatrix == 0:
    print("The system does not have a unique solution because the determinant is 0.")
    
else:
    detx = det3(x)
    dety = det3(y)
    detz = det3(z)


    print(f"The system has the unique solution ({detx / detmatrix}, {dety / detmatrix}, {detz / detmatrix})")
