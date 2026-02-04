from itertools import count
from operator import index
from os import remove
"""
grades=[10.2,3.3,6.7]
row_value=0
for grade in grades:
    row_value+=grade
print(row_value)

grades=[10.2,3.3,6.7]
row_value=0
for grade in grades:
    print(f"the num is{grade}")
    print(type(grade))
    row_value+=grade
    grades[0],grades[-1]=grades[-1],grades[0]
print(grades)
print(grades[0])
print(grades [-1])"""

"""nens=["nisim","sara","tohar","oshri","m"]
nems_and_grades=["nisim","sara","tohar","oshri","m",10.2,3.3,6.7]
for i in range(len(nems_and_grades)):
    nems_and_grades[i]=nems_and_grades[i]
    print(nems_and_grades[i])
    print(nems_and_grades [0])
"""
"""bnna=[]
food=input("3food")
bnna.extend(food.split())
print(bnna)"""

"""n=123456789
num=[n]
print(n/123)
"""
"""ns=[1,2,3,4,5,6,7,8,9]
miitel_index=len(ns)//2
print(ns[ miitel_index])"""



"""num = [9, 8, 9, 6, 5]
num1 = True
for i in range(len(num) - 1):
    if num[i] < num[i+1]:
        num1 = False
        break
if num1:
    print("The list True")
else:
    print("The list is False")"""


"""baba = [1, 2, 1, 2, 4, 3, 5, 4, 6, 1, 3, 1, 3, 1]
most_num = None
highest_count = 0
for num in set(baba):
    count = baba.count(num)
    if count > highest_count:
        highest_count = count
        most_num = num

print(f"The number {most_num} appears {highest_count} times.")"""

"""skeil=[2,-4,3,-6,3,8,9]
num=[]
while len (skeil)  > 0:
    item=skeil.pop()
    if (item) < 0:
        item=abs (item)
    num.append(item)
print(skeil)
print(num)"""


"""xz = input("Enter letters: ")
limit = len(xz) / 2
found_winner = False  
for char in set(xz):
    count = xz.count(char)
    if count >= limit:
        print(f"The letter '{char}' appears {count} times (more than half!)")
        found_winner = True
if not found_winner:
    print("No letter appears more than half the time.")"""

"""kodcod=[15,28,78,90,90,100,70,70,70,70,80,80,80,80]
for char in set(kodcod):
    count = kodcod.count(char)
    print(f"The score '{char}' appears {count} times (got")
kodcod = [15, 28, 78, 90, 90, 100, 70, 70, 70, 70, 80, 80, 80, 80]
for i in range(len(kodcod)):
    count1 = sum(kodcod)
    if count1 >0:
    count2 = count1/len(kodcod)
print(count2)"""

"""numbers = [3, 8, 2, 10]
max_value = 0
for i in range(len(numbers)):
    if numbers[i] > max_value:
        max_value = numbers[i]
print("Max:", max_value)

grades = [80, 90, 70, 100]
total = 0
for grade in grades:
 total = total + grade
 if total >0:
     average = total / len(grades)
print("Average:", average)
#זה הקוד המתוקן
"""


















