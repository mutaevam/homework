#Задание 4
class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}  # {course: [grades,...]}

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка'
        if course not in self.courses_in_progress or course not in lecturer.courses_attached:
            return 'Ошибка'
        if not (isinstance(grade, (int, float)) and 0 <= grade <= 10):
            return 'Ошибка'
        lecturer.grades.setdefault(course, []).append(grade)
        return None

    def avg_hw_grade(self):
        total = 0
        count = 0
        for g_list in self.grades.values():
            total += sum(g_list)
            count += len(g_list)
        return (total / count) if count > 0 else 0.0

    # сравнения по средней оценке за домашние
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
        in_progress = ', '.join(self.courses_in_progress) if self.courses_in_progress else "Нет"
        finished = ', '.join(self.finished_courses) if self.finished_courses else "Нет"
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
        self.grades = {}  # оценки от студентов {course: [grades,...]}

    def avg_lecture_grade(self):
        total = 0
        count = 0
        for g_list in self.grades.values():
            total += sum(g_list)
            count += len(g_list)
        return (total / count) if count > 0 else 0.0

    # сравнения по средней оценке за лекции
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


# --- функции для задания №4 ---
def avg_students_course(students, course):
    """Средняя оценка за домашние по курсу среди списка студентов."""
    total = 0
    count = 0
    for student in students:
        if not isinstance(student, Student):
            continue
        grades = student.grades.get(course, [])
        total += sum(grades)
        count += len(grades)
    return (total / count) if count > 0 else 0.0


def avg_lecturers_course(lecturers, course):
    """Средняя оценка за лекции по курсу среди списка лекторов."""
    total = 0
    count = 0
    for lecturer in lecturers:
        if not isinstance(lecturer, Lecturer):
            continue
        grades = lecturer.grades.get(course, [])
        total += sum(grades)
        count += len(grades)
    return (total / count) if count > 0 else 0.0


# --- Полевые испытания: создаём по 2 экземпляра каждого класса и проверяем всё ---
if __name__ == "__main__":
    # Студенты
    s1 = Student('Алёна', 'Иванова', 'Ж')
    s2 = Student('Борис', 'Петров', 'М')

    s1.courses_in_progress += ['Python', 'Git']
    s1.finished_courses += ['Введение в программирование']

    s2.courses_in_progress += ['Python', 'C++']
    s2.finished_courses += ['Основы ООП']

    # Лекторы
    l1 = Lecturer('Иван', 'Иванов')
    l2 = Lecturer('Мария', 'Сидорова')

    l1.courses_attached += ['Python', 'C++']
    l2.courses_attached += ['Git', 'Python']

    # Ревьюеры
    r1 = Reviewer('Пётр', 'Петров')
    r2 = Reviewer('Ольга', 'Соколова')

    r1.courses_attached += ['Python', 'Git']
    r2.courses_attached += ['C++', 'Python']

    # Ревьюеры ставят оценки студентам (rate_hw)
    print(r1.rate_hw(s1, 'Python', 9))  # None
    print(r1.rate_hw(s1, 'Git', 10))    # None
    print(r2.rate_hw(s2, 'C++', 8))     # None
    print(r2.rate_hw(s2, 'Python', 7))  # None

    # Некорректные вызовы (должны вернуть 'Ошибка')
    print(r1.rate_hw(s1, 'C++', 5))     # Ошибка (r1 не прикреплён к C++)
    print(r1.rate_hw("not_student", 'Python', 5))  # Ошибка (не студент)

    # Студенты ставят оценки лекторам (rate_lecture)
    print(s1.rate_lecture(l1, 'Python', 8))  # None
    print(s1.rate_lecture(l2, 'Git', 9))     # None
    print(s2.rate_lecture(l1, 'Python', 7))  # None
    print(s2.rate_lecture(l1, 'C++', 8))     # None

    # Некорректные вызовы
    print(s1.rate_lecture(l1, 'C++', 11))    # Ошибка (оценка >10)
    print(s1.rate_lecture(r1, 'Python', 7))  # Ошибка (r1 не Lecturer)

    # Печать объектов (проверяем __str__)
    print("\n--- Печать объектов ---")
    print(s1)
    print()
    print(s2)
    print()
    print(l1)
    print()
    print(l2)
    print()
    print(r1)
    print()
    print(r2)

    # Проверяем сравнения
    print("\n--- Сравнения ---")
    print("s1 > s2 ?", s1 > s2)   # в зависимости от их средних оценок
    print("l1 > l2 ?", l1 > l2)

    # Средняя по курсу среди студентов
    students = [s1, s2]
    print("\nСредняя оценка студентов по курсу 'Python':",
          avg_students_course(students, 'Python'))
    print("Средняя оценка студентов по курсу 'Git':",
          avg_students_course(students, 'Git'))
    print("Средняя оценка студентов по курсу 'C++':",
          avg_students_course(students, 'C++'))

    # Средняя по курсу среди лекторов
    lecturers = [l1, l2]
    print("\nСредняя оценка лекторов по курсу 'Python':",
          avg_lecturers_course(lecturers, 'Python'))
    print("Средняя оценка лекторов по курсу 'Git':",
          avg_lecturers_course(lecturers, 'Git'))
    print("Средняя оценка лекторов по курсу 'C++':",
          avg_lecturers_course(lecturers, 'C++'))
