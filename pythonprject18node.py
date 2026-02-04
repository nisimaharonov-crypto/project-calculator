class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class stack:
    def __init__(self):
        self.top = None
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
    def __str__(self):
        current = self.top
        string = ""
        while current is not None:
            string += str(current.data)+ "->"
            current = current.next
        return string +"None"

my_stack = stack()
my_stack.push(42)
my_stack.push(15)
my_stack.push(3)
my_stack.push(4)
print(f"my stak is{my_stack}")
from inspect import stack

s=stack()
s.push(4)
s.push(15)
s.push(3)
while not s.isEmpty():
    print(s.pop)




