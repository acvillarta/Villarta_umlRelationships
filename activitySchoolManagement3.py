from abc import ABC, abstractmethod

class Person(ABC):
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

student1.display_name()
student1.get_age()
student1.study()
student1.role()
print('\n')
teacher1.display_name()
teacher1.get_age()
teacher1.teach()
teacher1.role()
print('\n')
principal1.display_name()
principal1.get_age()
principal1.manage_school()
principal1.role()
print('\n')
guidancecounselor1.display_name()
guidancecounselor1.get_age()
guidancecounselor1.assist_student()
guidancecounselor1.role()