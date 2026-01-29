#Задание 1: Наследование
class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        
class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        # список закреплённых курсов логично хранить на уровне родителя
        self.courses_attached = []

# дочерние классы наследуют всё от Mentor
class Lecturer(Mentor):
    pass

class Reviewer(Mentor):
    pass

# проверка
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) 
print(isinstance(reviewer, Mentor))  
print(lecturer.courses_attached)     
print(reviewer.courses_attached)     

