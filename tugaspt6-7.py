
def f(n):
    if n == 0:
        return 0
    elif n == 1:   
        return 1
    else:
        return f(n-1) + f(n-2)
    
print(f(3))

 
def f2(n):
    if n == 1:
        return 1
    else :
        return n * f2(n-1)
    
print(f2(7))