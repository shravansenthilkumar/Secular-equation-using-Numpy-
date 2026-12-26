# Secular-equation-using-Numpy-
Solving the secular equation any 2x2 and 3x3 matrix

Algorithm: Find the Secular or Characteristic Equation of a Matrix

1 Start.

2 Read the number of rows (row) and columns (col)

3 Create an empty list matrix

4 Loop row times, read each row of space-separated integers, and append it to matrix

5 Convert matrix into a NumPy array

6 If matrix.shape is (2, 2), compute the diagonal sum (dia = matrix[0][0] + matrix[1][1]) and determinant (det)

7 Print λ² (-dia) λ (round(det)) = 0 and go to Step 11

8 If matrix.shape is (3, 3), compute the diagonal sum (dia), sum of the three 2×2 principal minors (sdia), and determinant (det)

9 Print λ³ (-round(dia)) λ² (round(sdia)) λ (-round(det)) = 0 and go to Step 11

10 Otherwise, print "You cannot enter more than 3X3 matrix"

11 Stop.

Working model:

https://github.com/user-attachments/assets/37c33708-1375-4275-9a5b-98d75f5f1f9a

Proof:
<img width="914" height="1280" alt="WhatsApp Image 2026-12-26 at 10 15 08 PM" src="https://github.com/user-attachments/assets/a5da2e22-2430-49d9-8b4f-89b0395b09d1" />
<img width="1004" height="1280" alt="WhatsApp Image 2026-12-26 at 10 15 08 PM (1)" src="https://github.com/user-attachments/assets/76224c0c-8c21-4342-8d71-c16c82f10ce0" />


