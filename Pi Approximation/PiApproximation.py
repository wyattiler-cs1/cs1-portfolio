#PiApproximation.py

"""This program will find the approximation of pi within the user's error
tolerance. pi = 4 - 4/3 + 4/5 - 4/7 or 3.14159..."""



print("We are finding the ninimum number of terms needed to get an approximation of pi accurate within our error tolerance. \n")

error = float(input("Input error tolerance:"))

print("Number of Terms \t PI Approximation")
PI_approx = 0
PI = 3.14159265358989
k = 1

while error < abs(PI_approx - PI):
    PI_end = (4  * (-1) ** (k+1)) / (2 * k-1)
    PI_approx = PI_approx + PI_end
   
    print(f"{k}\t \t \t \t \t{PI_approx: .6f}")
    k += 1
    
actual_error =  PI - PI_approx
    
print(f"After {k-1} terms, pi is apporximately {PI_approx: .6f}.")
print (f"Our error is {abs(actual_error):.6f} which is less than or equal to {error:.6f}.")
