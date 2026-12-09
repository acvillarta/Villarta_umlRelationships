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

student = Student('Lina', 20)
teacher = Teacher("Mona", 30)
principal = Principal("Mr. X", 55)
guidancecounselor = GuidanceCounselor('Mrs. Leah', 42)

teacher.display_name()
teacher.get_age()
teacher.teach()
print("\n")
student.display_name()
student.get_age()
student.study()
print('\n')
principal.display_name()
principal.get_age()
principal.manage_school()
print('\n')
guidancecounselor.display_name()
guidancecounselor.get_age()
guidancecounselor.assist_student()
print('\n')

object_list = [student, teacher, principal, guidancecounselor]

for i in object_list:
    i.role()
    