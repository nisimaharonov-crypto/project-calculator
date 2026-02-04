"""str1=input("word")
def poledrom():
    str2=str1
    str3=str2[::-1]
    if str3 == str2 :
        print("True")
    else:
        print("False")
poledrom()"""

"""num=7
for i in range(num) :
   def numbes():
       print(range(i))
   numbes()"""

"""lest1=[1,2,3,4,5,6,7,8,9]
def convert_to_grand_total():
    lest2=lest1
    c=(sum(lest2))
    print(c)
convert_to_grand_total()"""


"""list_num = [1, 2, 3, 4, 5, 6, 7, 8, 9]


def print_pyramid():
    # Print going up
    for i in list_num:
        s=i * "*"
    for i in list_num[::-1]:
        print(i * ["*"])


print_pyramid()"""


"""def plus(a,b):
    return a+b
pass
def times(a,b):
   return a*b

pass

def both_fon(num):
    next_num=num+1
    prev_num=num-1
    val1 = times(num, next_num)
    val2 = plus(num, next_num)
    val3 = times(num, prev_num)
    val4 = plus(num, prev_num)
    return [val1, val2, val3, val4]
result = both_fon(10)
print(f" {result}")"""

"""def num(* args ):
   return sum(args)
print(num(1,2,3,4,5,6,7,8,9))
num()"""

"""def num(* args ):
    return (args)
num1=num(1,2,3,4,5,6,7,8,9)
print(num1[::2])"""



"""import math
def quadratic_equation(a, b, c):
    delta = (b ** 2) - (4 * a * c)
    denom = 2 * a
    if delta < 0:
        print("No Solution (Flush)")
    elif delta == 0:
        x = -b / denom
        print(f"One solution: {x}")
    else:
        root_delta = math.sqrt(delta)
        x1 = (-b + root_delta) / denom
        x2 = (-b - root_delta) / denom
        print(f"Solution 1: {x1}")
        print(f"Solution 2: {x2}")
quadratic_equation(1, -3, 2)
"""

"""def create_dictionary(**kwargs):
    return kwargs
result = create_dictionary(name="Nisim", car="Camaro", color="Yellow")
print(result)"""

