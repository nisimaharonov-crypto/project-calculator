"""def timer():
    import time
    start=time.time()
    for i in range(100000000):
        x=1
        end=time.time()
        (print(end-start)
         (f"{end-start:.4f}"))



def my_decorator(funci):
    def wrapper():
        print("befor ran func")
    funci()
    print("akter ran func")
    return wrapper
@my_decorator
@timer
def a ():
    print("a")
a()"""



def timer():
    import time
    start=time.time()
    for i in range(100000000):
        x=1
        end=time.time()
        (print(end-start)
         (f"{end-start:.4f}"))

@timer
def my_time():

    def num():
        print(234**2)