from abc import ABC, abstractmethod
class person(ABC):
    @abstractmethod
    def id_check(self   ):
        pass
class student(person):
    def id_check(self):
        print("do something")
yosi=(343221233)
print(f"the student id is {yosi}")

