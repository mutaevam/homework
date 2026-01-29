#Задание 3: Полиморфизм
class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}  # оценки за домашние задания: {course: [grades,...]}

    def rate_lecture(self, lecturer, course, grade):
        """Студент ставит оценку лектору."""
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка'
        if course not in self.courses_in_progress or course not in lecturer.courses_attached:
            return 'Ошибка'
        if not (isinstance(grade, (int, float)) and 0 <= grade <= 10):
            return 'Ошибка'
        lecturer.grades.setdefault(course, []).append(grade)
        return None

    def avg_hw_grade(self):
        """Средняя оценка студента за домашние (скаляр)."""
        total = 0
        count = 0
        for grades in self.grades.values():
            total += sum(grades)
            count += len(grades)
        return (total / count) if count > 0 else 0.0

    # сравнение студентов по средней оценке за домашние
    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.avg_hw_grade() < other.avg_hw_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.avg_hw_grade() > other.avg_hw_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.avg_hw_grade() == other.avg_hw_grade()

    def __str__(self):
        avg = f"{self.avg_hw_grade():.1f}"
        in_progress = ', '.join(self.courses_in_progress)
        finished = ', '.join(self.finished_courses)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg}\n"
                f"Курсы в процессе изучения: {in_progress}\n"
                f"Завершенные курсы: {finished}")


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}  # оценки студентов за лекции: {course: [grades,...]}

    def avg_lecture_grade(self):
        total = 0
        count = 0
        for grades in self.grades.values():
            total += sum(grades)
            count += len(grades)
        return (total / count) if count > 0 else 0.0

    # сравнение лекторов по средней оценке за лекции
    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.avg_lecture_grade() < other.avg_lecture_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.avg_lecture_grade() > other.avg_lecture_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.avg_lecture_grade() == other.avg_lecture_grade()

    def __str__(self):
        avg = f"{self.avg_lecture_grade():.1f}"
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg}")


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        """Ревьюер ставит оценку студенту за домашнее задание."""
        if not isinstance(student, Student):
            return 'Ошибка'
        if course not in self.courses_attached or course not in student.courses_in_progress:
            return 'Ошибка'
        if not (isinstance(grade, (int, float)) and 0 <= grade <= 10):
            return 'Ошибка'
        student.grades.setdefault(course, []).append(grade)
        return None

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")


# --- Демонстрация (как в задании и дополнительные проверки) ---
if __name__ == "__main__":
    # исходные объекты
    lecturer = Lecturer('Иван', 'Иванов')
    reviewer = Reviewer('Пётр', 'Петров')
    student = Student('Алёхина', 'Ольга', 'Ж')

    # привязки и оценки
    student.courses_in_progress += ['Python', 'Java']
    lecturer.courses_attached += ['Python', 'C++']
    reviewer.courses_attached += ['Python', 'C++']

    print(student.rate_lecture(lecturer, 'Python', 7))   # None
    print(student.rate_lecture(lecturer, 'Java', 8))     # Ошибка (лектор не прикреплён к Java)
    print(student.rate_lecture(lecturer, 'С++', 8))      # Ошибка (обычно "C++" != "С++")
    print(student.rate_lecture(reviewer, 'Python', 6))   # Ошибка (reviewer не Lecturer)

    print(lecturer.grades)  # {'Python': [7]}

    print(reviewer.rate_hw(student, 'Python', 9))  # None
    print(student.grades)  # {'Python': [9]}

    # демонстрация __str__
    best_student = Student('Ruoy', 'Eman', 'your_gender')
    best_student.courses_in_progress = ['Python', 'Git']
    best_student.finished_courses = ['Введение в программирование']
    best_student.grades = {'Python': [10, 9], 'Git': [9, 10]}
    print()
    print(best_student)

    some_lecturer = Lecturer('Some', 'Buddy')
    some_lecturer.grades = {'Python': [10, 9, 10], 'C++': [9]}
    print()
    print(some_lecturer)

    some_reviewer = Reviewer('Some', 'Buddy')
    print()
    print(some_reviewer)

    # сравнение лекторов и студентов
    lec1 = Lecturer('L', 'One'); lec1.grades = {'A':[9,9], 'B':[10]}
    lec2 = Lecturer('L', 'Two'); lec2.grades = {'A':[8,8], 'B':[9]}
    print()
    print("lec1 > lec2 ?", lec1 > lec2)  # True

    s1 = Student('S', 'One', 'm'); s1.grades = {'py':[10,9]}
    s2 = Student('S', 'Two', 'f'); s2.grades = {'py':[8,7]}
    print("s1 > s2 ?", s1 > s2)  # True
