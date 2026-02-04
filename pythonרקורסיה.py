"""def print_hello(num):
    if num ==0:
        return
    print("hello")
    print_hello(num-1)
print_hello(5)"""

"""def print_hello(num):
    if num ==0:
        return
    print("hello")
    print_hello(num-1)
    print(num)
print_hello(5)"""

"""def fattorlal(n):
    if n==1:
        return 1
    return n*fattorlal(n-1)
print(fattorlal(700))"""

"""def fun(num):
    if num<10:
        return num
    m=num %10
    d=num//10
    return m + fun(d)
print(fun(56))"""


def fun(num):
    if num<10:
        return num
    m=len_num(num)
    d=num%10
    return d
print(fun(82))