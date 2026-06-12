class Student :
    def __init__(self, name, surname, gender) :
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade) :
        if isinstance(lecturer,
                      Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached :
            if course in lecturer.grades :
                lecturer.grades[course] += [grade]
                return 'Оценка добавлена'
            else :
                lecturer.grades[course] = [grade]
                return 'Оценка добавлена'
        else :
            return 'Ошибка'
    def __str__(self) :
        return (f'Имя: {self.name} \n'
                f'Фамилия:{self.surname}\n'
                f'Средняя оценка за домашние задания :{self.average_grade_homeworks()}\n'
                f'Курсы в процессе изучения :{", ".join(map(str,self.courses_in_progress))}\n'
                f'Завершенные курсы{", ".join(map(str,self.finished_courses))}')
    def average_grade_homeworks (self):
        avg = 0
        for curs, scores in self.grades.items() :
            if scores :
                avg += sum(scores) / len(scores)
            else :
                avg += 0
        return avg
    def __eq__(self, other):
        return self.average_grade_homeworks() == other.average_grade_homeworks()
    def __gt__(self, other):
        return self.average_grade_homeworks() > other.average_grade_homeworks()
    def __lt__(self, other):
        return self.average_grade_homeworks() < other.average_grade_homeworks()
class Mentor :
    def __init__(self, name, surname) :
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self) :
        return f'Имя: {self.name} \n\fФамилия:{self.surname}'


class Lecturer(Mentor) :
    def __init__(self, name, surname) :
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self) :
        return f'Имя: {self.name} \nФамилия:{self.surname}\nСредняя оценка за лекции :{self.average_grade_lictures()}'

    def average_grade_lictures(self) :
        avg = 0
        for curs, scores in self.grades.items() :
            if scores :
                avg += sum(scores) / len(scores)
            else :
                avg += 0
        return avg
    def __eq__(self, other):
        return self.average_grade_lictures() == other.average_grade_lictures()
    def __gt__(self, other):
        return self.average_grade_lictures() > other.average_grade_lictures()
    def __lt__(self, other):
        return self.average_grade_lictures() < other.average_grade_lictures()

class Reviewer(Mentor) :
    def rate_hw(self, student, course, grade) :
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress :
            if course in student.grades :
                student.grades[course] += [grade]
                return 'Оценки обновлены'
            else :
                student.grades[course] = [grade]
                return 'Оценки обновлены'
        else :
            return 'Ошибка'

    def __str__(self) :
        return f'Имя: {self.name} \nФамилия:{self.surname}'

# создание экземпляра класса
lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Петр', 'Петров')
reviewer1 = Reviewer('Василий', 'Васильев')
reviewer2 = Reviewer('Зинаида', 'Павловна')
student1 = Student('Алёхина', 'Ольга', 'Ж')
student2 = Student('Капабланка', 'Хосе', 'М')
# добавление курсов студентам и лекторам
student1.courses_in_progress += ['Python', 'Java', 'C++']
student2.courses_in_progress += ['Зоология', 'Физиология', 'Химия']
lecturer1.courses_attached += ['Python', 'C++']
lecturer2.courses_attached += ['Физиология', 'Химия']
reviewer1.courses_attached += ['Python', 'Java']
reviewer2.courses_attached += ['Зоология', 'Физиология']
# оценки
student1.rate_lecture(lecturer1, 'Python', 7)
student1.rate_lecture(lecturer1, 'Python', 8)
student1.rate_lecture(lecturer1, 'C++', 9)
print(student1.rate_lecture(lecturer2, 'Java', 7))
student2.rate_lecture(lecturer2, 'Физиология', 7)
student2.rate_lecture(lecturer2, 'Химия', 8)
student2.rate_lecture(lecturer2, 'Химия', 10)
print(student2.rate_lecture(reviewer1, 'Python', 6))

reviewer1.rate_hw(student1,'Python',3)
reviewer1.rate_hw(student1,'C++',5)
reviewer1.rate_hw(student1,'Java',4)
reviewer1.rate_hw(student1,'Python',5)
print(reviewer1.rate_hw(student1,'Химия',5))


reviewer2.rate_hw(student2,'Химия',5)
reviewer2.rate_hw(student2,'Физиология',5)
print(reviewer2.rate_hw(student2,'Java',2))
print(reviewer2.rate_hw(student2,'Python',3))

print(lecturer1)
print(lecturer2)
print(student1)
print(student2)
print(reviewer1)
print(reviewer2)
print(lecturer1>lecturer2)
print(student1>student2)
print(student1<student2)

#Реализованы 2 функции:
#Подсчет средней оценки студентов по курсу.
#Подсчет средней оценки лекторов по курсу.

def avg_students_score(course_name: str,students_list) -> str:
    avg = 0
    count = 0
    for student in students_list :
        if course_name in student.grades :
            avg+=sum(student.grades[course_name])/len(student.grades[course_name])
            count+=1
    return f'Средний балл студентов за курс {course_name} : '+str(avg/count)

all_students=[student1,student2] #Список всех учеников
print(avg_students_score('Физиология',all_students))

def avg_lecturers_score(course_name: str,lecturers_list) -> str:
    avg = 0
    count = 0
    for lecturer in lecturers_list :
        if course_name in lecturer.grades :
            avg+=sum(lecturer.grades[course_name])/len(lecturer.grades[course_name])
            count+=1
    return f'Средняя оценка лекторов за {course_name} : '+str(avg/count)

all_lecturers=[lecturer1,lecturer2] #Список всех учеников
print(avg_lecturers_score('Python',all_lecturers))