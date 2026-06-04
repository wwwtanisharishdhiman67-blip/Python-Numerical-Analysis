#To sort in descending order by selection sort 
n = [5,4,2,1,6]
l=len(n)
for i in range(l): 
    small=n[i]
    p=i
    for j in range(i+1,l-1):
        if n[j]>small:
            small=n[j]
            p=j
    n[p]=n[i]
    n[i]=small
print(n)

# Sorting in descending order by insertion sort 
n = [5,4,2,1,6]
l=len(n)
for i in range(1,l):
    small=n[i]
    j=i-1
    while j>=0 and n[j]<small:
        n[j+1]=n[j]
        j=j-1
    n[j+1]=small
print(n)

import numpy as np
arr=np.array([1,2,3])
k=np.append(arr,5)
print(arr)
print(k)

# False position method

def f(x):
    return x**3 - x - 1

a = 1
b = 2
tol = 0.001

while (abs(a - b) > tol):
    if f(a) * f(b) >= 0:
        print("False position method fails")
        break
    else:
        step = 1
        
        x = (a * f(b) - b * f(a)) / (f(b) - f(a))
        
        if f(a) * f(x) < 0:
            b = x
        elif f(b) * f(x) < 0:
            a = x
        
        step += 1

print(x, "is the required answer of the equation provided")

n=5
for i in range(1,n+1):
    for j in range(1,i+1,-1):
        print(j, end = "")
    print()
    

n = 5

diff = [[0 for i in range(n)] for j in range(n)]

k = 2
for i in range(n):
    for j in range(n):
        diff[i][j] = k
        k += 2

for i in range(n):
    for j in range(n-i):
        print(diff[i][j], end=" ")
    print()

import math

# Input Data
x = [1891, 1901, 1911, 1921, 1931]
y = [46, 66, 81, 93, 101]
n = len(x)
x_tar = 1925  # Target Year
h = x[1] - x[0]

# Backward Difference Table

b_diff = [[0 for _ in range(n)] for _ in range(n)]
for i in range(n):
    b_diff[i][0] = y[i]

for j in range(1, n):
    for i in range(n - 1, j - 1, -1):
        b_diff[i][j] = b_diff[i][j-1] - b_diff[i-1][j-1]

# Printing the Table
print("\nBackward Difference Table:")
print("y\t∇y\t∇²y\t∇³y\t∇⁴y")
print("-" * 40)
for i in range(n):
    for j in range(i + 1):
        print(f"{b_diff[i][j]:.2f}", end="\t")
    print()

# Calculation using Newton's Backward Formula

u = (x_tar - x[n-1]) / h
result = b_diff[n-1][0]
term = 1.0

for i in range(1, n):
    term *= (u + (i - 1))
    result += (term / math.factorial(i)) * b_diff[n-1][i]

print(f"\nEstimated population for {x_tar} is: {result:.4f} thousand")

import math

# Input Data from Question 1
x = [1891, 1901, 1911, 1921, 1931]
y = [46, 66, 81, 93, 101]
n = len(x)
x_tar = 1895  # Target Year
h = x[1] - x[0]

# Forward Difference Table

f_diff = [[0 for _ in range(n)] for _ in range(n)]

# Initializing the first column with y values
for i in range(n):
    f_diff[i][0] = y[i]

for j in range(1, n):
    for i in range(n - j):
        f_diff[i][j] = f_diff[i+1][j-1] - f_diff[i][j-1]

# Printing the Difference Table
print("\nForward Difference Table:")
print("y\tΔy\tΔ²y\tΔ³y\tΔ⁴y")
print("-" * 40)
for i in range(n):
    for j in range(n - i):
        print(f"{f_diff[i][j]:.2f}", end="\t")
    print()

p = (x_tar - x[0]) / h
result = f_diff[0][0]
term = 1.0

for i in range(1, n):
    term *= (p - (i - 1))
    result += (term / math.factorial(i)) * f_diff[0][i]

print(f"\nEstimated population for {x_tar} is: {result:.4f} thousand")

import math

# Input Data
x = [0, 4, 8, 12, 16]
y = [14, 24, 32, 35, 40]
n = len(x)
x_tar = 9 
h = x[1] - x[0]

# Step 1: Find central index (x0)
# Since 9 is closest to 8, x[2] is our origin (index 2)
origin_idx = 2 

# Central Difference Table
g_diff = [[0 for _ in range(n)] for _ in range(n)]
for i in range(n):
    g_diff[i][0] = y[i]

for j in range(1, n):
    for i in range(n - j):
        g_diff[i][j] = g_diff[i+1][j-1] - g_diff[i][j-1]

# Printing the Table
print("\nCentral Difference Table:")
for i in range(n):
    for j in range(n - i):
        print(f"{g_diff[i][j]:.2f}", end="\t")
    print()

# Gauss Forward Formula:
# y_u = y0 + u(Δy0) + [u(u-1)/2!]Δ²y_{-1} + [(u+1)u(u-1)/3!]Δ³y_{-1} + ...
u = (x_tar - x[origin_idx]) / h

# Term 0: y0
result = g_diff[origin_idx][0]

# Manual implementation of the first few terms for Gauss Forward
# Term 1: u * Δy0
term1 = u * g_diff[origin_idx][1]

# Term 2: u(u-1)/2! * Δ²y_{-1}
term2 = (u * (u - 1) / math.factorial(2)) * g_diff[origin_idx - 1][2]

# Term 3: (u+1)u(u-1)/3! * Δ³y_{-1}
term3 = ((u + 1) * u * (u - 1) / math.factorial(3)) * g_diff[origin_idx - 1][3]

# Term 4: (u+1)u(u-1)(u-2)/4! * Δ⁴y_{-2}
term4 = ((u + 1) * u * (u - 1) * (u - 2) / math.factorial(4)) * g_diff[origin_idx - 2][4]

result += term1 + term2 + term3 + term4

print(f"\nUsing Gauss Forward, y({x_tar}) is: {result:.4f}")

import math

# Input Data
x = [1901, 1911, 1921, 1931, 1941, 1951]
y = [12, 15, 20, 27, 39, 52]
n = len(x)
x_tar = 1936
h = x[1] - x[0]
origin_idx = 3 # x0 = 1931

# Difference Table
diff = [[0 for _ in range(n)] for _ in range(n)]
for i in range(n): diff[i][0] = y[i]
for j in range(1, n):
    for i in range(n - j):
        diff[i][j] = diff[i+1][j-1] - diff[i][j-1]

# Gauss Backward Formula
u = (x_tar - x[origin_idx]) / h
# y0 + u*Δy_{-1} + u(u+1)/2! * Δ²y_{-1} + ...
res = diff[origin_idx][0]
res += u * diff[origin_idx - 1][1]
res += (u * (u + 1) / 2) * diff[origin_idx - 1][2]
res += ((u + 1) * u * (u - 1) / 6) * diff[origin_idx - 2][3]

print(f"Gauss Backward Result for {x_tar}: {res:.4f}")

import math

x = [0, 5, 10, 15, 20, 25, 30]
y = [0, 0.0875, 0.1763, 0.2679, 0.364, 0.4663, 0.5774]
n = len(x)
x_tar = 16
h = 5
origin_idx = 3 # x0 = 15

# Difference Table (Standard Forward)
diff = [[0 for _ in range(n)] for _ in range(n)]
for i in range(n): diff[i][0] = y[i]
for j in range(1, n):
    for i in range(n - j):
        diff[i][j] = diff[i+1][j-1] - diff[i][j-1]

u = (x_tar - x[origin_idx]) / h

# Stirling Formula Terms
term1 = u * (diff[origin_idx][1] + diff[origin_idx-1][1]) / 2
term2 = (u**2 / 2) * diff[origin_idx-1][2]
term3 = (u * (u**2 - 1) / 6) * (diff[origin_idx-1][3] + diff[origin_idx-2][3]) / 2

res = diff[origin_idx][0] + term1 + term2 + term3
print(f"Stirling Result for tan(16°): {res:.4f}")

x = [0.2, 0.6, 1.0, 1.4, 1.8]
y = [0.39104, 0.33322, 0.24197, 0.14973, 0.07895]
n, x_tar, h, origin_idx = len(x), 1.2, 0.4, 2

diff = [[0 for _ in range(n)] for _ in range(n)]
for i in range(n): diff[i][0] = y[i]
for j in range(1, n):
    for i in range(n-j): diff[i][j] = diff[i+1][j-1] - diff[i][j-1]

u = (x_tar - x[origin_idx]) / h
# Bessel Formula
term0 = (diff[origin_idx][0] + diff[origin_idx+1][0]) / 2
term1 = (u - 0.5) * diff[origin_idx][1]
term2 = (u * (u - 1) / 2) * (diff[origin_idx-1][2] + diff[origin_idx][2]) / 2

res = term0 + term1 + term2
print(f"Bessel Result for p(1.2): {res:.5f}")

x = [15, 20, 25, 30, 35, 40]
y = [12.849, 16.351, 19.524, 22.396, 24.999, 27.356]
n, x_tar, h, origin_idx = len(x), 26, 5, 2 # x0=25, x1=30

diff = [[0 for _ in range(n)] for _ in range(n)]
for i in range(n): diff[i][0] = y[i]
for j in range(1, n):
    for i in range(n-j): diff[i][j] = diff[i+1][j-1] - diff[i][j-1]

u = (x_tar - x[origin_idx]) / h
v = 1 - u

# Everett's Formula (using 2nd order)
res = (v * y[origin_idx]) + (u * y[origin_idx+1])
res += (v * (v**2 - 1) / 6) * diff[origin_idx-1][2]
res += (u * (u**2 - 1) / 6) * diff[origin_idx][2]

print(f"Everett Result for f(26): {res:.4f}")

x = [-1, 0, 2, 3]
y = [-8, 3, 1, 12]
n = len(x)
x_tar = 1
res = 0

for i in range(n):
    term = y[i]
    for j in range(n):
        if i != j:
            term *= (x_tar - x[j]) / (x[i] - x[j])
    res += term

print(f"Lagrange Result for f(1): {res:.4f}")

import math

# Input Data
x = [4, 5, 7, 10, 11, 13]
y = [48, 100, 294, 900, 1210, 2028]
n = len(x)
targets = [8, 15]

dd = [[0 for _ in range(n)] for _ in range(n)]

# First column is y values
for i in range(n):
    dd[i][0] = y[i]

# Calculating Divided Differences
for j in range(1, n):
    for i in range(n - j):
        numerator = dd[i+1][j-1] - dd[i][j-1]
        denominator = x[i+j] - x[i]
        dd[i][j] = numerator / denominator

# Printing the Table
print("\nNewton's Divided Difference Table:")
header = "x\ty\t1st DD\t2nd DD\t3rd DD\t4th DD\t5th DD"
print(header)
print("-" * 65)
for i in range(n):
    print(f"{x[i]}", end="\t")
    for j in range(n - i):
        print(f"{dd[i][j]:.2f}", end="\t")
    print()

# Function to calculate value at target x
def interpolate(x_val):
    result = dd[0][0]
    for i in range(1, n):
        term = dd[0][i]
        for k in range(i):
            term *= (x_val - x[k])
        result += term
    return result

# Final Output for both targets
print("-" * 65)
for t in targets:
    val = interpolate(t)
    print(f"The value of f({t}) is: {val:.2f}")

import math

# Q1: f'(1.1) and f''(1.1)
x = [1.0, 1.2, 1.4, 1.6, 1.8, 2.0]
y = [0.0, 0.128, 0.554, 1.296, 2.432, 4.0]
h = 0.2
x_tar = 1.1
n = len(x)

# Table
diff = [[0 for _ in range(n)] for _ in range(n)]
for i in range(n): diff[i][0] = y[i]
for j in range(1, n):
    for i in range(n-j): diff[i][j] = diff[i+1][j-1] - diff[i][j-1]

# p for x=1.1 (p = (1.1 - 1.0)/0.2 = 0.5)
p = (x_tar - x[0]) / h

# First Derivative Formula: (1/h) * [ Δy0 + (2p-1)/2 * Δ²y0 + (3p²-6p+2)/6 * Δ³y0 ]
dy = (1/h) * (diff[0][1] + ((2*p - 1)/2)*diff[0][2] + ((3*p**2 - 6*p + 2)/6)*diff[0][3])
# Second Derivative Formula: (1/h²) * [ Δ²y0 + (p-1) * Δ³y0 ]
d2y = (1/(h**2)) * (diff[0][2] + (p - 1)*diff[0][3])

print(f"Q1: f'(1.1) = {dy:.4f}, f''(1.1) = {d2y:.4f}")



# Q2: Speed at t=5 (Backward Difference because 5 is near the end)
t = [0, 1, 2, 3, 4, 5, 6]
dist = [0, 2.5, 8.5, 15.5, 24.5, 36.5, 50]
h_q2 = 1
# y'(5) using Backward at index 5
# dy = (1/h) * [ ∇yn + (2p+1)/2 * ∇²yn ... ] where p = (5-5)/1 = 0
speed = (dist[5] - dist[4]) + (1/2)*( (dist[5]-dist[4]) - (dist[4]-dist[3]) )
print(f"Q2: Speed at t=5 is {speed:.2f} m/s")

x = [1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2]
y = [2.7183, 3.3201, 4.0552, 4.9530, 6.0496, 7.3891, 9.0250]
n, h, origin_idx = len(x), 0.2, 3

diff = [[0 for _ in range(n)] for _ in range(n)]
for i in range(n): diff[i][0] = y[i]
for j in range(1, n):
    for i in range(n-j): diff[i][j] = diff[i+1][j-1] - diff[i][j-1]

# Stirling Derivative Formulas at x = x0 (so p=0)
# y'0 = (1/h) * [ (Δy0 + Δy_{-1})/2 ]
dy_stirling = (1/h) * ((diff[origin_idx][1] + diff[origin_idx-1][1]) / 2)
# y''0 = (1/h²) * [ Δ²y_{-1} ]
d2y_stirling = (1/(h**2)) * (diff[origin_idx-1][2])

print(f"Q3: y'(1.6) = {dy_stirling:.4f}, y''(1.6) = {d2y_stirling:.4f}")

x = [7.47, 7.48, 7.49, 7.50, 7.51, 7.52, 7.53]
y = [0.193, 0.195, 0.198, 0.201, 0.203, 0.206, 0.208]
n, h, origin_idx = len(x), 0.01, 3 # x0 = 7.50

diff = [[0 for _ in range(n)] for _ in range(n)]
for i in range(n): diff[i][0] = y[i]
for j in range(1, n):
    for i in range(n-j): diff[i][j] = diff[i+1][j-1] - diff[i][j-1]

# Bessel's First Derivative at p=0
# y' = (1/h) * [ Δy0 - 1/4(Δ²y_{-1} + Δ²y0) ]
dy_bessel = (1/h) * (diff[origin_idx][1] - (1/4)*(diff[origin_idx-1][2] + diff[origin_idx][2]))

print(f"Q4: y'(7.5) = {dy_bessel:.4f}")

x = [2, 4, 9, 13, 16, 21, 29]
y = [57, 1345, 66340, 402052, 1118209, 4287844, 21242820]
n = len(x)

dd = [[0 for _ in range(n)] for _ in range(n)]
for i in range(n): dd[i][0] = y[i]
for j in range(1, n):
    for i in range(n - j):
        dd[i][j] = (dd[i+1][j-1] - dd[i][j-1]) / (x[i+j] - x[i])

# For a third derivative f'''(x), the value is 6 * (3rd Divided Difference)
# if the 3rd differences are constant. Otherwise, we differentiate the DD polynomial.
third_deriv = 6 * dd[0][3] 

print(f"Q5: y'''(5) is approximately {third_deriv:.2f}")

# Input Data (Note: x values are not sorted, which Lagrange handles fine)
x = [0, 2, 5, 1]
y = [0, 8, 125, 1]
n = len(x)
x_tar = 4

# Derivative of Lagrange Basis Polynomial L_i'(x)
def lagrange_derivative(target, i, x_list):
    n_pts = len(x_list)
    sum_val = 0
    # Formula for L_i'(x): L_i(x) * sum( 1 / (x - x_j) ) for j != i
    # But more robustly: sum over k ( product over j != i,k of (x - x_j) ) / product over j != i of (x_i - x_j)
    
    denom = 1
    for j in range(n_pts):
        if i != j:
            denom *= (x_list[i] - x_list[j])
            
    numerator_sum = 0
    for k in range(n_pts):
        if k == i: continue
        term = 1
        for j in range(n_pts):
            if j != i and j != k:
                term *= (target - x_list[j])
        numerator_sum += term
        
    return numerator_sum / denom

# Total derivative y'(x) = sum( y_i * L_i'(x) )
dy_dx = 0
for i in range(n):
    dy_dx += y[i] * lagrange_derivative(x_tar, i, x)

print(f"Q6: The derivative y'(4) using Lagrange is: {dy_dx:.2f}")

x = [0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0]
y = [1.23, 1.58, 2.03, 4.32, 6.25, 8.36, 10.23, 12.45]
h = 0.2
n = len(x)

# Simpson's 1/3 Rule: (h/3) * [y0 + yn + 4(y1+y3...) + 2(y2+y4...)]
# Note: This requires an even number of intervals. 
# If intervals are odd, Trapezoidal is safer.
sum_odd = 0
sum_even = 0

for i in range(1, n-1):
    if i % 2 != 0:
        sum_odd += y[i]
    else:
        sum_even += y[i]

integral = (h / 3) * (y[0] + y[n-1] + 4 * sum_odd + 2 * sum_even)
print(f"Q7: Integral using Simpson's 1/3 Rule: {integral:.4f}")

x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
y = [543, 512, 501, 489, 453, 400, 352, 310, 250, 172, 95]
h = 1 # Step size is constant at 1
n = len(x)

# Trapezoidal Rule: (h/2) * [y0 + yn + 2 * (y1 + y2 + ... + yn-1)]
sum_internal = sum(y[1:-1])
integral_trap = (h / 2) * (y[0] + y[n-1] + 2 * sum_internal)

print(f"Q8: Integral using Trapezoidal Rule: {integral_trap:.2f}")

# Question 9: Simpson's Rule
x = [-0.6, -0.5, -0.4, -0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3]
y = [4, 2, 5, 3, -2, 1, 6, 4, 2, 8]
h = 0.1

# Simpson's 1/3 Rule for first 6 intervals (index 0 to 6)
s13 = (h/3) * (y[0] + y[6] + 4*(y[1] + y[3] + y[5]) + 2*(y[2] + y[4]))

# Simpson's 3/8 Rule for last 3 intervals (index 6 to 9)
s38 = (3*h/8) * (y[6] + 3*y[7] + 3*y[8] + y[9])

total_integral = s13 + s38
print(f"Q9 Result: The integral value is {total_integral:.4f}")

# Question 10: Boole's Rule for River Cross-section
# x = [0, 10, 20, 30, 40, 50, 60, 70, 80]
y = [0, 4, 7, 9, 12, 15, 14, 8, 3]
h = 10

# Boole's Formula: (2h/45) * [7y0 + 32y1 + 12y2 + 32y3 + 14y4 + 32y5 + 12y6 + 32y7 + 7y8]
area = (2 * h / 45) * (7*y[0] + 32*y[1] + 12*y[2] + 32*y[3] + 14*y[4] + 32*y[5] + 12*y[6] + 32*y[7] + 7*y[8])

print(f"Q10 Result: Approximate area of cross-section is {area:.2f} sq. m")

import math

# Question 11: Weddle's Rule
a, b = 0.4, 1.6
n = 12
h = (b - a) / n

def f(x_val):
    return x_val / math.sinh(x_val)

y = [f(a + i*h) for i in range(n + 1)]

# Weddle's Coefficients for 12 intervals
coeffs = [1, 5, 1, 6, 1, 5, 2, 5, 1, 6, 1, 5, 1]

sum_val = sum(coeffs[i] * y[i] for i in range(n + 1))
integral = (3 * h / 10) * sum_val

print(f"Q11 Result: The value of the integral is {integral:.6f}")

# Question 12: Linear Least Squares Fit
x = [71, 68, 73, 69, 67, 65, 66, 67]
y = [69, 72, 70, 70, 68, 67, 68, 64]
n = len(x)

sum_x = sum(x)
sum_y = sum(y)
sum_xx = sum(i**2 for i in x)
sum_xy = sum(x[i] * y[i] for i in range(n))

# Normal Equations: 
# 1) n*a + b*sum_x = sum_y
# 2) a*sum_x + b*sum_xx = sum_xy
b = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x**2)
a = (sum_y - b * sum_x) / n

print(f"Q12 Result: The fitted line is y = {a:.4f} + ({b:.4f})x")

import math

# Question 13: Exponential Least Squares Fit
x = [2, 4, 6, 8, 10]
y = [4.077, 11.084, 30.128, 81.897, 222.62]
n = len(x)

# Linearize: Y = ln(y), A = ln(a)
Y = [math.log(val) for val in y]

sum_x = sum(x)
sum_Y = sum(Y)
sum_xx = sum(i**2 for i in x)
sum_xY = sum(x[i] * Y[i] for i in range(n))

# Calculate b and A
b = (n * sum_xY - sum_x * sum_Y) / (n * sum_xx - sum_x**2)
A = (sum_Y - b * sum_x) / n
a = math.exp(A)

print(f"Q13 Result: Constants are a = {a:.4f}, b = {b:.4f}")
print(f"Final Equation: y = {a:.4f} * e^({b:.4f}x)")

# Question 14: Fitting a curve y = ax + bx^2
x = [1, 2, 3, 4, 5]
y = [1.8, 5.1, 8.9, 14.1, 19.8]
n = len(x)

# Calculating the required summations
sum_x2 = sum(i**2 for i in x)
sum_x3 = sum(i**3 for i in x)
sum_x4 = sum(i**4 for i in x)
sum_xy = sum(x[i] * y[i] for i in range(n))
sum_x2y = sum((x[i]**2) * y[i] for i in range(n))

# The system of linear equations is:
# (sum_x2)a + (sum_x3)b = sum_xy
# (sum_x3)a + (sum_x4)b = sum_x2y

# Using Cramer's Rule to solve the 2x2 system
# | sum_x2  sum_x3 |
# | sum_x3  sum_x4 |
D = (sum_x2 * sum_x4) - (sum_x3 * sum_x3)

# Determinant for 'a'
Da = (sum_xy * sum_x4) - (sum_x2y * sum_x3)

# Determinant for 'b'
Db = (sum_x2 * sum_x2y) - (sum_x3 * sum_xy)

a = Da / D
b = Db / D

print(f"Q14 Result:")
print(f"The constants are: a = {a:.4f}, b = {b:.4f}")
print(f"The best fit curve is: y = ({a:.4f})x + ({b:.4f})x^2")

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score, f1_score

# URL se data load ho raha hai [cite: 18, 19, 20]
url = "titanic.csv"
df = pd.read_csv(url)

# Missing values check [cite: 23]
print("Missing Values:\n", df.isnull().sum())

# Faltu columns drop karna [cite: 24, 25]
cols_to_drop = ['PassengerId', 'Name', 'Ticket', 'Cabin', 'Embarked']
df = df.drop(columns=cols_to_drop)

# Gender ko numbers me map karna [cite: 27]
df['Sex'] = df['Sex'].map({'male': 1, 'female': 0})

# Khali Age ko median se bharna [cite: 30]
df['Age'] = df['Age'].fillna(df['Age'].median())

# X (features) aur y (target) alag karna [cite: 34, 35, 36]
X = df.drop(columns=['Survived'])
y = df['Survived']

# Train-test split [cite: 39]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Logistic Regression train aur test [cite: 48, 49, 52]
log_model = LogisticRegression(max_iter=1000)
log_model.fit(X_train, y_train)
y_pred_log = log_model.predict(X_test)

# Naive Bayes train aur test [cite: 55, 56, 58]
gnb_model = GaussianNB()
gnb_model.fit(X_train, y_train)
y_pred_gnb = gnb_model.predict(X_test)

# Final Results Table [cite: 68, 81]
results_table = pd.DataFrame({
    'Model': ['Logistic Regression', 'Gaussian Naive Bayes'],
    'Accuracy': [accuracy_score(y_test, y_pred_log), accuracy_score(y_test, y_pred_gnb)],
    'Precision': [precision_score(y_test, y_pred_log), precision_score(y_test, y_pred_gnb)],
    'Recall': [recall_score(y_test, y_pred_log), recall_score(y_test, y_pred_gnb)],
    'F1-Score': [f1_score(y_test, y_pred_log), f1_score(y_test, y_pred_gnb)]
})

print("\n--- Final Performance Comparison ---")
print(results_table)





from sklearn.model_selection import train_test_split

X = [[i] for i in range(10)]
y = [i%2 for i in range(10)]

# 30% test data, reproducible split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

print("Train:", X_train)
print("Test:", X_test)


# Sample list
my_list = [1, 2, 3, 4, 2, 7, 8, 8, 3]

# Duplicate nikalne ka shortcut
duplicates = []

for x in set(my_list):
    if my_list.count(x) > 1:
        duplicates.append(x)

print("Duplicate elements are:", duplicates)



