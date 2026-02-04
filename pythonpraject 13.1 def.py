"""def jump_rope():
    print("Jump Rope 1.....2....3...")
(jump_rope())"""

"""def wake_up():
    print("קם מהמיטה")
    pass
def eat_breakfast():
    print("אוכל ארוחת בוקר")
    pass
def go_to_school():
    print("יוצא לבית ספר")
    pass

a=0
while a<=3:
    wake_up()
    a=a+1
    if a<3:
        eat_breakfast()
        a=a+1
    if a<3:
        (go_to_school())
        a=a+1
        break"""

"""#: כתוב תוכנה עם שלוש פונקציות:
def drive () :
    print("הפרמדיק נוסע באמבולנס להציל מישהו")
    pass
def people_save ():
 print("פרמדיק מציל חיים")
 pass
def base_to_return ():
    print( "פרמדיק חוזר לבסיס")
    pass

mission_complete=False

a = 0
while a <= 3:
    drive()
    a = a + 1
    people_save()
    if people_save():
        mission_complete=True
        a = a + 1
        base_to_return()
    else:
        mission_complete=False
        a = a + 1
        if mission_complete:= False:
            print("mission feld")
        if mission_complete==True:
            print("mission complete")
            #לא עובד"""

coffee_ready=False
def water_boil():
    print("מרתיח מים")
    pass
def  coffee_brew() :
   print( "מכין קפה")
   pass
def sugar_add () :
    print("מוסיף סוכר")
    pass
def coffee_serve () :
    global coffee_ready
    coffee_ready = True
    print("מגיש את הקפה")


water_boil()
coffee_brew()
sugar_add()
coffee_serve()
if coffee_ready==True :
    print("coffee ready")
else:
    print("coffee not ready")