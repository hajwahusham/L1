import time

# most efficient (number of iteration is the same irrespective of the value of n)
def fun1(n):
    return n*(n+1)/2

# number of iterations increase as value of n increases
def fun2(n):
    sum = 0
    for i in range(1, n+1):
        sum += i
    return sum

# most inefficient (no. of iterations increase at a faster rate than the value of n)
def fun3(n):
    sum = 0
    for i in range(1, n+1):
        for j in range(i, i+1):
            sum += i
    return sum

n = 1000
fun1(n)
fun2(n)
fun3(n)