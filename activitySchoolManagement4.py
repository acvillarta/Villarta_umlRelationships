from abc import ABC, abstractmethod

class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def display_name(self):
        print(f"Name: {self.name}")

    def get_age(self):
        print(f"Age: {self.__age}")

    @abstractmethod
    def role(self):
        pass
    
class Student(Person):
    def study(self):
        print(f"{self.name} is studying.")

    def role(self):
        print(f'{self.name} is a student')

class Teacher(Person):
    def teach(self):
        print(f"{self.name} is teaching.")

    def role(self):
        print(f'{self.name} is a teacher')

student = Student('Lina', 20)
teacher = Teacher("Mona", 30)


teacher.display_name()
teacher.get_age()
teacher.teach()
teacher.role()
print("\n")
student.display_name()
student.get_age()
student.study()
student.role()

