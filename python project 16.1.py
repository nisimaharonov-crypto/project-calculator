"""class cat:
    def __init__(self,name,age):
        self.name=name
        self.age=age

my_cat=cat("mitzi",11)
his_cat=cat("pitzi",13)
print(my_cat.name)
print(my_cat.age)
print(his_cat.name)
print(his_cat.age)
print(my_cat.__dict__ )"""

"""class cat():
    def __init__(self,name):
        self.name=name
[{"mitzy" :"Mitzy","pitzy": "Pitzy","ytziy":" Yitzy","shmitzy": "Shmitzy","ditzy": "Ditzy","nitzy":" Nitzy",
  "zitsy":" Zitsy","gitzy":" Gitzy","lizziy": "Lizzy","shitzy":" Shitzy"}]"""
"""

class cat:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"A cat named {self.name}"

names_list = ["Mitzy", "Pitzy", "Yitzy", "Shmitzy", "Ditzy",
              "Nitzy", "Zitsy", "Gitzy", "Lizzy", "Shitzy"]

cats_dict = {}

for n in names_list:

    cats_dict[n.lower()] = cat(n)

print(cats_dict["mitzy"])

print("-" * 20)
for c in cats_dict.values():
    print(c)
"""


"""class cat:

    def __init__(self, name):
        self.name = name

    def change_name(self, new_name):
        self.name = new_name

my_cat = cat("Mitzi")
print(f"Original Name: {my_cat.name}")

my_cat.change_name("Pitzi")

print(f"New Name: {my_cat.name}")"""

"""class eti:

    def __init__(self, name,sum_bank):
        self.name = name
        self.sum_bank = sum_bank

    def change_name(self, new_name,new_sum_bank):
        self.name = new_name
        self.sum_bank = new_sum_bank

my_benk = eti("eti",150000)
print(f"Original Name: {my_benk.name}")


my_benk.change_name("ofer",150000)
print(f"New Name: {my_benk.name}")
"""

"""class tail:
    def __init__(self,leng,color):
        self.leng= leng
        self.color = color
    def __str__(self):
                return f"A tail len {self.leng} with color {self.color}"
    def cut_tail(self):
        self.leng = self.leng // 2
        print(self.leng)
    def zerbib(self ):
        print("hhhhhh")
x=tail(15,"red")
xy=tail(12,"blue")
x.cut_tail()
x.zerbib()
print(x.leng)
print(x.color)
print(xy)"""

class tail:
    def __init__(self,name,age,leng,color):
        super().__init__(name,age,leng,color)
        self._eyecoler=eyecoler
    shui=siamesecat("shui",22,14,"brown","")
    print(shui_tail_color)
