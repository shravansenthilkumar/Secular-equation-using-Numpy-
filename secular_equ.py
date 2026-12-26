import numpy as np

row = int(input("Enter the number of rows: "))
col = int(input("Enter the numbe  of colums: "))

matrix = []

for i in range(row):
    row = [int (x) for x in input(f"Row{i+1}:").split()]
    matrix.append(row)
    
matrix = np.array(matrix)

if matrix.shape == (2,2):
    print("This is 2X2 matrix")
    
    dia = matrix[0][0]+matrix [1][1]
    print("The diagonal addtion of a matrix: ",dia)
    
    det = np.linalg.det(matrix)
    print("The determine of a matrix: ",round(det))
    
    adia = -1 * dia
    adet = 1 * round(det)
    print("----The Secular equation----")
    print("λ²",adia,"λ",adet,"=",0)
    
elif matrix.shape == (3,3):
    print("This is 3x3 matrix")
    
    dia = matrix[0][0]+matrix[1][1]+matrix[2][2]
    print("The diagonal of a matrix: ",dia)
    
    aone = np.linalg.det(matrix[1:,1:])
    atwo = np.linalg.det(matrix[np.ix_([0,2],[0,2])])
    athree = np.linalg.det(matrix[:2,:2])
    
    sdia = aone + atwo + athree
    print("The diagonal determine of a matrix: ",round(sdia))
    
    det = np.linalg.det(matrix)
    print("The determine of a matrix",round(det))
    
    adia = -1 * round(dia)
    asdia = 1 * round(sdia)
    adet = -1 * round(det)
    print("----The Secular equation----")
    print("λ³",adia,"λ²",asdia,"λ",adet,"=",0)
    
else:
    print("You cannot enter more than 3X3 matrix")


