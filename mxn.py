def fun1(m, n):
    ans = m * n
    return ans

def fun2(m, n):
    ans = 0
    for i in range (m):
        ans += n
    return ans

m = int(input("enter number m: "))
n = int(input("enter number n: "))  
print(fun1(m,n))
print(fun2(m,n))