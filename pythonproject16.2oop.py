"""class animal:
    def __init__(self):""""""
import random
class animal:
    def __init__(self,name,age,num_kids,color):
        self.name=name
        self.age=age
        self.num_kids=num_kids
        self.color=color
    def tail(self,thkns,leng,speed):
        self.thkns=thkns
        self.leng=leng
        self.speed=speed


x=animal("dog",23,5,"red")
x.tail(thkns=2,leng=5,speed=10)
print(f"name:{x.name},age:{x.age},num_kids:{x.num_kids},color:{x.color}")
print(f"Tail info -> Length: {x.leng}, Speed: {x.speed}")

class cat(animal):
    def __init__(self,color):
        super().__init__(legs=4,diet_type="Carnivore (Meat eater)", color=color)
        cat1=cat(color="blue")
        cat2=cat(color="red")
        print("--- Cat 1 ---")
        cat1.show_details()

        print("--- Cat 2 ---")
        cat2.show_details()"""


import random


class animal:
    def __init__(self, name, age, num_kids, color):
        self.name = name
        self.age = age
        self.num_kids = num_kids
        self.color = color

    def show_details(self):
        print(f"Details: {self.name}, Color: {self.color}")


class cat(animal):
    def __init__(self, color):
        super().__init__(name="Generic Cat", age=2, num_kids=0, color=color)
    def mice_hunted_get(self):
        sum_mice = random.randint(0, 10)
        print(f"This cat hunted {sum_mice} mice!")

my_cat = cat(color="Blue")
my_cat.show_details()
my_cat.mice_hunted_get()

import random


class animal:
    def __init__(self, name, age, num_kids, color):
        self.name = name
        self.age = age
        self.num_kids = num_kids
        self.color = color

    def show_details(self):
        print(f"Details: {self.name}, Color: {self.color}")


class cat(animal):
    def __init__(self, color):
        super().__init__(name="Generic Cat", age=2, num_kids=0, color=color)
        self.counter_mice = 0

    def mouse_hunt(self):
        self.counter_mice += 1
        print("Got one! ")

    def mice_hunted_get(self):
        print(f"Total mice hunted so far: {self.counter_mice}")
        return self.counter_mice

my_cat = cat(color="Black")
my_cat.mouse_hunt()
my_cat.mouse_hunt()
my_cat.mouse_hunt()

print("-" * 20)
my_cat.mice_hunted_get()

