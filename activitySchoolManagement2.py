class Person:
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
    

# Reflection
# I think it is better to access __age through the get_age() method because it is private and cannot be accessed directly from outside the class. 

class Student(Person):
    def study(self):
        print(f'{self.name} is studying')

student1 = Student("Mona", 20)

student1.display_info()
student1.study()