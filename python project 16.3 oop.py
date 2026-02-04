
"""class Cat:
    def __init__(self, name, color):
        self.name = name
        self.color = color
    def __eq__(self, other):
        if self.name == other.name and self.color == other.color:
            return True
        else:
            return False

cat1 = Cat("Mitzi", "Black")
cat2 = Cat("Mitzi", "Black")
cat3 = Cat("Pitzi", "White")

print(f"Is cat1 == cat2? {cat1 == cat2}")
print(f"Is cat1 == cat3? {cat1 == cat3}")"""


"""class person:
    def __init__(self, id):
        self.id = id
    def h_slepp(self):
        print("8 hours")
    def eat(self):
        print("time to eat")

class student(person):
    def __init__(self, id):
        super() .__init__(id)
    def h_sleep(self):
        print("5 hours")
avi= student(2345)
avi.h_sleep()
avi.eat()"""


class bank:
    def __init__(self, balance):
        self.balance = balance
        self._balance = balance
        self.__balanccr= balance
    def print_balance(self):#getter
       return (self.__balanccr)
shai= bank(100)
shai.balance*=-1
shai._balanccr


