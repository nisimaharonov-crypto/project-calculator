"""a=[1,2,3,5,6,7,8,78,0]
print(a[-3])
print(a[1])

a=[1,2,3,5,6,7,8,78,0]
a[0],a[-1]=a[-1],a[0]
a[1],a[-2]=a[-2],a[1]
a[2],a[-3]=a[-3],a[2]
a[3],a[-4]=a[-4],a[3]
print(a)"""
from itertools import count
from os import remove

"""a=[1,4,0,2,8]
print( (a[0],[1],[2]))
print( (a[1],[2],[4]))
print( (a[-1],[-2],[-3]))
a=a[::-1]
print(a)"""

#removeאפשר למחוק גם ללא ידיעה על מיקום אלא השם של האיבר עצמו אבל מוחק רק את הראשון
#pop מוחק אבל צריך מיקום
#2:5 יחזיר עד מקום 4 "עד ולא עד בכלל"
#הוא עוצר בפסיק ליפני כי הוא מתחיל לספור מהסוגריים[]
#1-5 6-2
"""lst = ["a", "b", "c", "d", "e"]"""
#a מוחק את כל הרשימה
#b מחניס את x במקום 2
#c מוחק את b
#d הופך את הרשימה
#6
#a שגיאה
#b שגיאה כיוו שwater לא קיים ברשימה
#7
#a-pop
#b-רשימה שמעבירים לרשימה חדשה זה בעצם העתק ונשתמש ב oppend כדי לבדוק את זה
#c pop()להוציא את האיבר and insert להכניס למקום ספציפי
#d- lst.insert(2, "")
#8-
#a lst[::2]
#b middle_index = len(list) // 2
#three_middle = list[middle_index - 1 : middle_index + 2]
#c pop(0) pop(-1)
#d pop([0::2]) [::-1]
#9
"""e = ["תפוח", "בננה", "תפוח", "אגס", "תפוח"]

keep = e[0]
for i in range(len(e) - 1, 0, -1):
    if e[i] == keep:
        e.pop(i)
print(e)"""


"""rs=["abracadbra"]
print(rs[0][0:4])"""

"""gti=[" Now, sir, a war is won "]
print(gti[0][::-1])"""

#שגיעה כיוו שפייטון קולט אותם התןר מספר שונה

"""s= "programming"
print(s[0:3])
print(s[3:7])
print(s[8:])
print(s[1::2])"""




