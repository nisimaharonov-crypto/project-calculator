"""def last_digit_match(a, b):
    if a % 10 == b % 10:
        return True
    else:
        return False
print("ferst chek")
print(last_digit_match(234,534))"""

"""SECRET = 42
guess = 0


# כאן תכתוב את לולאת ה-while
# התנאי צריך להיות: כל עוד הניחוש שונה (!) מהסוד
while guess >= 0:
    tray = int(input("guess a number: "))
    if tray != SECRET:
        print("you guessed incorrectly")
        guess = guess + 1

    elif tray == SECRET:
        print("you guessed correctly")
        break"""

"""class Student:
    def __init__(self, name, grade):
        self._name = name
        self._grade = grade

    def is_passed(self):
        if self._grade >= 60:
            return True
        else:
            return False
s1=Student("nosh",85)
print("chek the student grade")
print(s1.is_passed())"""


"""def transform(words):
    new_list = []  
    for word in words:
        length = len(word)
        first_char = word[0]
        last_char = word[-1]
        transformed_word = (first_char * length) + (last_char * length)
        new_list.append(transformed_word)
    return new_list
print(transform(['cat', 'yes', 'go']))"""

"""list_1 = []
list_2 = []
for num in range(3):
    list_1.append(num)
print(list_1)
last = list_1[-1] // 2
length = len(list_1) * 2
data = {"last": last, "length": length}
for i in range(data["length"]):
    if i < len(list_1):
        item = list_1[i]
        list_2.append((item - 1) ** 2)
    else:
        list_2.append(1 - (i % 2))
print(list_2)
is_in_list = data['last'] in list_2
print(is_in_list)
while list_2:
    list_1.append(list_2.pop())
print(len(list_1))



# --- מחלקת הבסיס ---
class Item:
    def __init__(self, title, year):
        self.title = title
        self.year = year

# --- המחלקות היורשות (IS-A) ---
class Magazine(Item):
    pass  # אין משהו מיוחד שביקשו למגזין, אז הוא יורש הכל

class DVD(Item):
    pass

class Book(Item):
    def __init__(self, title, year):
        super().__init__(title, year) # קורא לבנאי של אבא
        self.chapters = [] # Book HAS-A list of Chapters (הכלה)

    def add_chapter(self, chapter):
        self.chapters.append(chapter)

# --- מחלקה שמוכלת בתוך ספר ---
class Chapter:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

# --- המערכת הראשית (המנהלת) ---
class Library:
    def __init__(self):
        self.items = [] # Library HAS-A list of Items (הכלה)

    def add_item(self, item):
        self.items.append(item)"""


"""def words_to_symbols(arr):
    res = []
    while arr:
        # שורה 1: שולפים את המילה האחרונה ובודקים את אורכה
        l = len(arr.pop())
        s = ""
        for i in range( l ):
            # שורה 2: מוסיפים סולמית
            s += "#"
        # שורה 3: מוסיפים לרשימה
        res.append(s)
    # שורה 4: החזרה
    return res"""

"""def loop_mat(ist):
    n = len(ist)
    new_mat=[]
    for row in range(n):
        new_row = []
        for i in range(n):
            index =(i+row)%n
            new_row.append(ist[index])
        new_mat.append(new_row)
    return new_mat
my_list = [1, 2, 3]
result = loop_mat(my_list)
for r in result:
    print(r)"""
# אתחול משתנים
"""max_num = None  # כרגע אין מקסימום כי לא הוכנס כלום
odd_count = 0  # מונה לאי-זוגיים

print("הכנס מספרים (הקש 0 כדי לסיים):")

while True:
    num = int(input("Enter number: "))

    # 1. בדיקת תנאי יציאה
    if num == 0:
        break

    # 2. בדיקת מספר אי-זוגי
    # אם שארית החלוקה ב-2 שונה מ-0, סימן שהוא אי-זוגי
    if num % 2 != 0:
        odd_count += 1

    # 3. בדיקת המספר הגדול ביותר
    # אם זה המספר הראשון (max_num הוא None)
    # או אם המספר החדש גדול מהמקסימום הנוכחי
    if (max_num is None) or (num > max_num):
        max_num = num

# --- סיום והדפסה ---

if max_num is not None:
    print(f"The largest number is: {max_num}")
    print(f"Count of odd numbers: {odd_count}")
else:
    print("לא הוכנסו מספרים כלל.")


def multiply_by_position(numbers):
    result = []
    # השלמה 1: רצים על האינדקסים מ-0 ועד סוף הרשימה
    for i in range(len(numbers)):
        # השלמה 2: מוסיפים לרשימה את (המספר * (המיקום + 1))
        result.append(numbers[i] * (i + 1))
    return result

# --- בדיקה ---
print(multiply_by_position([3, 5, 2, 4]))
"""

"""class Library:
    # 1. הבנאי: מאתחל שם ורשימת ספרים ריקה
    def __init__(self, name):
        self.name = name
        self.books = []  # אתחול רשימה ריקה

    # 2. הוספת ספר (רק אם הוא לא קיים)
    def add_book(self, title):
        if title in self.books:
            return False  # הספר כבר קיים, נכשלנו
        else:
            self.books.append(title)
            return True   # הספר נוסף בהצלחה

    # 3. הסרת ספר (רק אם הוא קיים)
    def remove_book(self, title):
        if title in self.books:
            self.books.remove(title)
            return True   # הספר הוסר בהצלחה
        else:
            return False  # הספר לא נמצא ברשימה

    # 4. החזרת מספר הספרים
    def count_books(self):
        return len(self.books)

    # יצירת ספרייה
my_lib = Library("City Library")

    # בדיקה 1: הוספת ספרים
print(my_lib.add_book("Harry Potter"))  # צפוי: True
print(my_lib.add_book("Python Basics"))  # צפוי: True

    # בדיקה 2: ניסיון להוסיף ספר כפול
print(my_lib.add_book("Harry Potter"))  # צפוי: False (כי הוא כבר שם)

    # בדיקה 3: ספירה
print(my_lib.count_books())  # צפוי: 2

    # בדיקה 4: הסרה
print(my_lib.remove_book("Python Basics"))  # צפוי: True
print(my_lib.remove_book("Math 101"))  # צפוי: False (לא קיים)

    # בדיקה סופית
print(my_lib.books)  # נשאר רק עם הארי פוטר"""



"""

num= int(input("Enter number between 1 and 50: "))
for i in range(1,num+1):
    if i % 3 == 0 and i % 5 == 0:
        print("a""b")

    elif i % 3 == 0:
        print("b")

    elif i % 5 == 0:
        print("c")"""


num = int(input("Enter number between 1 and 50: "))

# תיקון 1: מתחילים מ-1 ועד num (כולל)
for i in range(1, num + 1):

    # תיקון 2: שימוש ב-elif ומחיקת ה-break
    if i % 3 == 0 and i % 5 == 0:
        print(f"{i}: ab")  # הוספתי את i להדפסה כדי שיהיה ברור
        # כאן אין break - ממשיכים למספר הבא בלולאה באופן טבעי

    elif i % 3 == 0:
        print(f"{i}: b")

    elif i % 5 == 0:
        print(f"{i}: c")


