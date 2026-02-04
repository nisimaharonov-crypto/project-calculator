"""def a():
    print("a")
def b():
    print("b")
def c():
    print("c")
fun_list=[a,b,c]
for i in fun_list:
    i()"""
"""from curses.ascii import isupper, islower, isdigit"""

"""def a(num1):
    return num1**2
def b(num2):
    return num2**0.5
def c(num3):
    return num3**3

fun_list=[a,b,c]
for i in  (fun_list):
   print( i(2))"""



my_list = ['L', 'k', '2', '@']

def check_upper(lst):
    for i in lst:
        if i.isupper():
            return True
    return False

def check_lower(lst):
    for i in lst:
        if i.islower():
            return True
    return False

def check_num(lst):
    for i in lst:
        if i.isdigit():
            return True
    return False

def check_special(lst):
    for i in lst:
        if not i.isalnum():
            return True
    return False

fun_list = [check_upper, check_lower, check_num, check_special]
count_true = 0

for func in fun_list:
    if func(my_list) == True:
        count_true += 1

if count_true == 4:
    print("True")
else:
    print("False")

