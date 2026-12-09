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

class Principal(Person):
    def manage_school(self):
        print(f'{self.name} is managing the school')

    def role(self):
        print(f'{self.name} is the principal')

class GuidanceCounselor(Person):
    def assist_student(self):
        print(f'{self.name} is assisting a student')

    def role(self):
        print(f'{self.name} is a guidance counselor')

student1 = Student("Mona", 20)
teacher1 = Teacher('Lina', 40)
principal1 = Principal('Mr. X', 55)
guidancecounselor1 = GuidanceCounselor('Mrs. Leah', 42)

student1.display_info()
student1.study()
print('\n')
teacher1.display_info()
teacher1.teach()
print('\n')
principal1.display_info()
principal1.manage_school()
print('\n')
guidancecounselor1.display_info()
guidancecounselor1.assist_student()
print('\n')

object_list = [student1, teacher1, principal1, guidancecounselor1]

for i in object_list:
    i.role()