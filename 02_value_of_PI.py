import time as T
import math as M
import random as R
def compute_PI(n):
    c_points=0
    for i in range(1,n):
        x = R.random()
        y = R.random()
        point = x*x+y*y
        if point<=1.0:
            c_points+= 1
    PI = 4*c_points/n
    return PI
n = 1000000
sum = 0
Total= 20
t1 = T.time()
prev=1
print("SN\t\tPI\t\t\t\tError\t\tTime")
for i in range(0,Total):
    t2 = T.time()
    PI = compute_PI(n)
    sum = sum+PI
    print(i,"\t\t",PI,"\t\t",M.fabs(PI-M.pi),prev/(t2-t1)*100,"%")
    prev = t2-t1
    if t2==t1:
        t2 = t1+1;
    n = n+1000000
C_PI = sum/Total
print("The corrected value of PI = ",C_PI)
