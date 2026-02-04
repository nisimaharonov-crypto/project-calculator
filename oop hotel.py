
class Person:
    def __init__(self, name, id_number):
        self.__name = name
        self.__id_number = id_number
    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self, name):
        if name is not None:
            self.__name = name
        else:
            raise ValueError("Name cannot be None")
    def __str__(self):
        return f"Name: {self.__name}, ID: {self.__id_number}"


p1 = Person("Nisim", "123456789")
print(p1)


print("\n2. בדיקת Getter:")
print(f"The name is: {p1.name}")


print("\n3. שינוי שם תקין:")
p1.name = "Moshe"
print(p1)


print("\n4. בדיקת שגיאה (הכנסת None):")
try:
    p1.name = None
except ValueError as e:
    print(f"הצלחה! המערכת תפסה את הטעות: {e}")


class room:
    def __init__(self, room_number, floor, price):
        if 1<= floor <= 15:
         self.__floor = floor
        else:
            raise ValueError("Floor must be between 1 and 15")

        if room_number  <= 150:
         self.__room_number = room_number
        else:
            raise ValueError("Room number must be between 1 and 150")
        self.__price = price
        self.__is_occupied = (False)
    @property
    def price(self):
        return self.__price
    def __str__ (self):
        return (f"Room number: {self.__room_number}, floor: {self.__floor}, price: {self.__price}")

class standard_room(room):
    def __init__(self, room_number, floor):
        super().__init__(room_number,floor,price=100)
        self.bed=2
    def __str__ (self):
        return(f"Room number: {super().__str__()}, floor: {self.__floor}, price: {self.__price}, bed: {self.bed}")

class suite(room):
    def __init__(self, room_number, floor):
        super().__init__(room_number,floor,price=300)
        self.has_jacuzzi = True
        self.bed=2
        self.has_view =True
        self.mr=56
    def __str__ (self):
        return (f"Room number: {self.__room_number}, floor: {self.__floor}, price: {self.__price},bed{self.bed},jacuzzi{self.has_jacuzzi},view{self.has_view},mr{self.mr}")




class customer(Person):
    def __init__(self,name ,id_number, call,room):
        super().__init__(name,id_number)
        self.call = call
        self.room = room
    def __str__(self):
        return(f"customer:{super().__str__()}\n ,clint{self.call}")
c1= customer( "sara", "98989898",'0545454858',"Room_404")
print(c1)


class servicer(Person):
    def __init__ (self,name,id_number,service,salary):
        super().__init__(name,id_number)
        self.service = service
        self.salary = salary
    def __str__(self):
        return(f"servicer:{super().__str__()} ,salary: {self.salary}")
s1= servicer("dan",234432234,"waiter",70)
print(s1)


class hotel:
    def __init__(self,name):
        self.__name = name
        self.rooms =[]
        self.customers=[]
    def add_room(self,room):
        self.rooms.append(room)
    def add_customer(self,customer):
        self.customers.append(customer)
    def __str__(self):
        return (f"{self.__name}, rooms:{self.rooms}, customers:{self.customers}")

# ==========================================
#           בדיקה ראשית (Main)
# ==========================================

print("--- 1. פתיחת המלון ---")
my_hotel = hotel("Aharonov")

print("\n--- 2. יצירת חדרים והוספתם למלון ---")
r1 = standard_room(101, 1)   # חדר רגיל
r2 = suite(145, 5)          # סוויטה

# שימוש בפונקציה שכתבת
my_hotel.add_room(r1)
my_hotel.add_room(r2)

print("\n--- 3. יצירת לקוחות והוספתם למלון ---")
# יצירת לקוח (שים לב שאנחנו שולחים לו את המשתנה r1 - החדר)
c1 = customer("Yossi", "123456789", "050-123456", r1)
c2 = customer("Anna", "987654321", "052-123456", r2)

# הוספה למלון
my_hotel.add_customer(c1)
my_hotel.add_customer(c2)

print("\n--- 4. דוח מסכם ---")
print(my_hotel)

