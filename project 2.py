#Задание 2: Атрибуты и взаимодействие классов
class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}  # оценки за домашние у студента

    def rate_lecture(self, lecturer, course, grade):
        # работает только для объектов Lecturer
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка'
        # проверяем, что студент записан на курс и лектор прикреплён к нему
        if course not in self.courses_in_progress or course not in lecturer.courses_attached:
            return 'Ошибка'
        # проверяем корректность оценки (10-балльная шкала)
        if not (isinstance(grade, (int, float)) and 0 <= grade <= 10):
            return 'Ошибка'
        # записываем оценку в словарь лектора
        if course in lecturer.grades:
            lecturer.grades[course].append(grade)
        else:
            lecturer.grades[course] = [grade]
        # явный None для соответствия выводу в примере
        return None


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        # у лектора — словарь оценок от студентов
        self.grades = {}


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        # ставит оценку студенту за домашнее
        if not isinstance(student, Student):
            return 'Ошибка'
        if course not in self.courses_attached or course not in student.courses_in_progress:
            return 'Ошибка'
        if not (isinstance(grade, (int, float)) and 0 <= grade <= 10):
            return 'Ошибка'
        if course in student.grades:
            student.grades[course].append(grade)
        else:
            student.grades[course] = [grade]
        return None


# --- проверка, как в задании ---
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))   # None
print(student.rate_lecture(lecturer, 'Java', 8))     # Ошибка (лектор не прикреплён к Java)
print(student.rate_lecture(lecturer, 'С++', 8))      # Ошибка (в примере 'С++' — кириллица/мистмэтч)
print(student.rate_lecture(reviewer, 'Python', 6))   # Ошибка (reviewer не Lecturer)

print(lecturer.grades)  # {'Python': [7]}

# дополнительная проверка: Reviewer ставит студенту оценки
print(reviewer.rate_hw(student, 'Python', 9))  # None
print(student.grades)  # {'Python': [9]}
