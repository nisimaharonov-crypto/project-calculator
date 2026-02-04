class menuitem:
    def __init__(self,name, category, price):
        self._name = name
        self.__category = category
        self._price = price

    def __str__(self):
        return (f"menu{self._name},{self._price}$")

class food(menuitem):
    def __init__(self,name,price,description):
        super().__init__(name,"food",price,)
        self.__description = description
    def __str__(self):
        return(f"mine_food{super().__str__()}{self.__description}")


class Drink(menuitem):
    def __init__(self, name, price, size="M"):
        super().__init__(name,"Drink" ,price, )
        self.__size = size
    def __str__(self):
        return (f"drink{super().__str__()},{self.__size}")
p1 = food("Schnitzel", 45, "Breaded Chicken")
p2 = Drink("Cola", 12, "L")
print(p1)
print(p2)

class BreadInventory:
    def __init__(self):
        self.__stock = {"Baguette":12,"parana":8,"pita":22}

    def hsow_stock(self ):
      print("---sum_bread---")
      for bread, amount in self.__stock.items():
        print(f"{bread}, {amount}")

class order:
    def __init__(self):
        self.__items = []
    def add_item(self, item):
        self.__items.append(item)
        print("f add item to order")

    def sum_total(self):
        total = 0
        for item in self.__items:
            total += item._price

        return total

    def __str__(self):
        str_order = "--- Order Details ---\n"
        for item in self.__items:
            str_order += f"{item}\n"
        str_order += f"Total to pay: {self.sum_total()}$"
        return str_order
print("\n--- בדיקת הזמנה חדשה ---")


my_order = order()
my_order.add_item(p1)
my_order.add_item(p2)
print(my_order)


class Table:
    def __init__(self, table_number, seats):
        self.table_number = table_number
        self.seats = seats
        self.is_occupied = False
        self.current_order = None
    def seat_guests(self):
        if self.is_occupied:
            print(f"Error: Table {self.table_number} is already taken!")
        else:
            self.is_occupied = True
            self.current_order = order()
            print(f"Table {self.table_number} is now occupied.")


    def close_table(self):
        if not self.current_order:
            print("No order to close.")
            return

        print(f"\n--- Final Bill for Table {self.table_number} ---")

        print(self.current_order)
        self.current_order = None
        self.is_occupied = False
        print(f"Table {self.table_number} is now FREE.")

    def __str__(self):
        status = "Occupied" if self.is_occupied else "Free"
        return f"Table {self.table_number} ({self.seats} seats) - [{status}]"
print("\n=== Restaurant Simulation ===")


t1 = Table(1, 4)
print(t1)


t1.seat_guests()
if t1.current_order:
    t1.current_order.add_item(p1)
    t1.current_order.add_item(p2)

t1.close_table()
print(t1)
class Restaurant:
    def __init__(self, name):
        self.name = name
        self.tables = []       # רשימת השולחנות
        self.menu = []         # רשימת המנות (התפריט)
        self.inventory = BreadInventory() # המלאי (אוטומטי)

    # פונקציה להוספת שולחן למסעדה
    def add_table(self, table):
        self.tables.append(table)

    # פונקציה להוספת מנה לתפריט
    def add_dish(self, dish):
        self.menu.append(dish)

    # פונקציה למציאת שולחן לפי מספר (חשוב מאוד להמשך!)
    def get_table(self, number):
        for t in self.tables:
            if t.table_number == number:
                return t
        print("Table not found.")
        return None

    # פונקציה למציאת מנה לפי שם
    def get_dish_by_name(self, name):
        for dish in self.menu:
            if dish._name == name: # שים לב לקו התחתון
                return dish
        print("Dish not found.")
        return None

    def __str__(self):
        return f"Restaurant: {self.name} | Tables: {len(self.tables)} | Menu Items: {len(self.menu)}"

print("--- 1. הקמת המערכת ---")
my_rest = Restaurant("Haifa Best Food")

# הוספת שולחנות (נניח שיש 3 שולחנות)
my_rest.add_table(Table(1, 4)) # שולחן 1, 4 כיסאות
my_rest.add_table(Table(2, 2))
my_rest.add_table(Table(3, 8))

# הוספת מנות לתפריט
# (נשתמש במחלקות שיצרנו קודם)
s1 = food("Schnitzel", 45, "With fries") # שים לב לשינוי לשמות המחלקות שלך
d1 = Drink("Cola", 12, "L")
bread1 = food("Hummus", 28, "With Olive Oil") # נניח שזה מוגדר כ-food אצלך כרגע

my_rest.add_dish(s1)
my_rest.add_dish(d1)
my_rest.add_dish(bread1)

print(my_rest) # מדפיס סיכום

print("\n--- 2. תרחיש לקוח ---")
# הלקוח מבקש לשבת בשולחן 1
t = my_rest.get_table(1)
t.seat_guests()
dish_to_order = my_rest.get_dish_by_name("Schnitzel")
if t.current_order and dish_to_order:
    t.current_order.add_item(dish_to_order)
t.close_table()


while True:
    print("\n--- מערכת ניהול מסעדה ---")
    print("1. הצג תפריט מנות")
    print("2. הושבת לקוחות (פתיחת שולחן)")
    print("3. הזמנת מנה לשולחן")
    print("4. סגירת חשבון")
    print("5. יציאה")

    choice = input("בחר אפשרות: ")
    if choice == "1":
        print("\n--- תפריט המסעדה ---")
        for dish in my_rest.menu:
            print(dish)
    elif choice == "2":
        t_num = int(input("הכנס מספר שולחן: "))
        table = my_rest.get_table(t_num)
        if table:
            table.seat_guests()
    elif choice == "3":
        t_num = int(input("לאיזה שולחן? "))
        table = my_rest.get_table(t_num)
        if table and table.current_order:
            dish_name = input("שם המנה להזמנה (למשל Schnitzel): ")
            dish = my_rest.get_dish_by_name(dish_name)

            if dish:
                table.current_order.add_item(dish)
        else:
            print("שגיאה: השולחן לא קיים או שעדיין לא הושבתם בו אורחים.")


    elif choice == "4":
        t_num = int(input("איזה שולחן רוצה חשבון? "))
        table = my_rest.get_table(t_num)
        if table:
            table.close_table()
    elif choice == "5":
        print("להתראות!")
        break  # עוצר את הלולאה

    else:
        print("אפשרות לא חוקית, נסה שוב.")