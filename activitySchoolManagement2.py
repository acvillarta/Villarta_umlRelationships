from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age
    
    def get_name(self):
        return self.name

    def get_age(self):
        return self.__age

    def display_info(self):
        print(f'Name: {self.name}')
        print(f'Age: {self.get_age()}')

    @abstractmethod
    def role(self):
        pass

# Reflection
# I think it is better to access __age through the get_age() method because it is private and cannot be accessed directly from outside the class. 

class Student(Person):
    def study(self):
        print(f'{self.name} is studying')

    def role(self):
        print(f'{self.name} is a student')

class Teacher(Person):
    def teach(self):
        print(f'{self.name} is teaching')

    def role(self):
        print(f'{self.name} is a teacher')

student1 = Student("Mona", 20)
teacher1 = Teacher('Lina', 40)

student1.display_info()
student1.study()
student1.role()
print('\n')
teacher1.display_info()
teacher1.teach()
teacher1.role()