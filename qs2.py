class Student:
    student_count = 0
    __all_averages = []

    def __init__(self, name, scores):
        if not isinstance(name, str):
            raise TypeError("u should enter a str")
        self.name = name
        if not scores:
            raise ValueError("u had to enter sth")
        if any(s < 0 or s > 100 for s in scores):
            raise ValueError("not in range")
        self.scores = scores

        Student.student_count += 1
        avg = self.average()
        Student.__all_averages.append(avg)

    def average(self):
        return round(sum(self.scores) / len(self.scores), 2)

    def __str__(self):
        return f"Student(name='{self.name}', average={self.average()})"

    @classmethod
    def global_average(cls):
        if not cls.__all_averages:
            return 0
        return round(sum(cls.__all_averages) / len(cls.__all_averages), 2)


class GradeBook:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        if not isinstance(student, Student):
            raise TypeError("u had to add a student")
        self.students.append(student)

    def top_student(self):
        if not self.students:
            return None
        top_avg = max(s.average() for s in self.students)
        top_students = []
        for s in self.students:
            if s.average() == top_avg:
                top_students.append(s)
        return top_students



student1 = Student("romina", [90, 100, 99])
student2 = Student("elena", [70, 76, 80])
student3 = Student("elaheh", [95, 92, 96])
# student3 = Student(123, [95, 92, 96])
# student3 = Student("arian", [95, 92, -1])
gradebook = GradeBook()
gradebook.add_student(student1)
gradebook.add_student(student2)
gradebook.add_student(student3)
print( Student.student_count)
print( Student.global_average())

top_students = gradebook.top_student()
for student in top_students:
    print(f"top student is '{student.name}' with '{student.average()}'")
