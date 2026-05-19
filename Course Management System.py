# a
class Person:
    def __init__(self, name, age, ID):
        self.name = name
        self.age = age
        self.ID = ID

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, ID: {self.ID}"


# b

class Student(Person):
    def __init__(self, name, age, ID, major):
        super().__init__(name, age, ID)
        self.major = major
        self.enrolled_courses = []

    def enrol(self, course):
        if len(course.enrolled_students) < course.max_capacity:
            self.enrolled_courses.append(course)
            course.add_student(self)

            print(f"{self.name} has been enrolled in {course.name} successfully.")

        else:
            print(f"Unfortunately {self.name} could not be enrolled in {course.name} as it is full.")

    def drop(self, course):
        if course in self.enrolled_courses:
            self.enrolled_courses.remove(course)
            course.remove_student(self)

            print(f"Student named {self.name} has dropped from {course.name}.")

        else:
            print(f"Student named {self.name} has not been enrolled in {course.name}.")

    def __str__(self):
        courses = ",".join([course.name for course in self.enrolled_courses])
        return f"{super().__str__()}, Major: {self.major}, Enrolled Courses: {courses}"


# c
class Professor(Person):
    def __init__(self, name, age, ID, department):
        super().__init__(name, age, ID)
        self.department = department
        self.courses_teaching = []

    def assign_course(self, course):
        self.courses_teaching.append(course)
        course.professor = self

        print(f"Professor {self.name} is teaching {course.name}.")

    def __str__(self):
        courses = ",".join([course.name for course in self.courses_teaching])
        return f"{super().__str__()}, Department: {self.department}, Courses Teaching: {courses}"


# d
class Course:
    def __init__(self, course_code, name, max_capacity):
        self.course_code = course_code
        self.name = name
        self.max_capacity = max_capacity
        self.professor = None
        self.enrolled_students = []

    def add_student(self, student):

        if len(self.enrolled_students) < self.max_capacity:
            self.enrolled_students.append(student)
        else:
            print(
                f"Unfortunately {student.name} could not be added to {self.name}: Maximum number of students reached.")

    def remove_student(self, student):

        if student in self.enrolled_students:
            self.enrolled_students.remove(student)

    def __str__(self):
        students = ",".join([student.name for student in self.enrolled_students])
        professor = self.professor.name if self.professor else "Professor does not exist."
        return f"Name: {self.name}, Enrolled Students: {students}, Professor: {professor}, Course Code: {self.course_code}"


# e
class University:
    def __init__(self, name):
        self.name = name
        self.courses = []
        self.students = []
        self.professors = []

    def add_course(self, course):
        self.courses.append(course)
        print(f"Course named {course.name} was added to the university.")

    def add_student(self,student):
        self.students.append(student)
        print(f"Student named {student.name} was added to the university.")

    def add_professor(self, professor):
        self.professors.append(professor)
        print(f"Professor named {professor.name} was added to the university.")

    def get_course(self, course_code):
        for course in self.courses:
            if course.course_code == course_code:
                return course

        print(f"Course name with code {course_code} does not exist.")

        return None

    def __str__(self):
        courses = '\n'.join([str(course) for course in self.courses])
        students = '\n'.join([str(student) for student in self.students])
        professors = '\n'.join([str(professor) for professor in self.professors])
        return f"University name: {self.name}\nCourses offered:\n{courses}\n\nStudents enrolled:\n{students}\n\nProfessors hired:\n{professors}"


def demo():
    university = University("Durban University of Technology")

    course1 = Course("BBA100", "Bachelor of Business Administration", 2)
    course2 = Course("BCOM500", "Bachelor of Commerce", 2)
    course3 = Course("COMSCI600", "Bachelor of Computer Science", 2)
    course4 = Course("PHSIO200", "Bachelor of Physiotherapy", 2)

    university.add_course(course1)
    university.add_course(course2)
    university.add_course(course3)
    university.add_course(course4)

    student1 = Student("Deandre", 20, "DLN101", "Computer Science")
    student2 = Student("Melody", 21, "MFP102", "Physiotherapy")
    student3 = Student("Tahiel", 19, "TG103", "Commerce")
    student4 = Student("Priyanka", 18, "PCP104 ", "Business Administration")

    university.add_student(student1)
    university.add_student(student2)
    university.add_student(student3)
    university.add_student(student4)

    professor1 = Professor("Mr Matthews", 45, "COM400", "Business")
    professor2 = Professor("Mrs Singh", 40, "PHY401", "Health Science")
    professor3 = Professor("Miss James", 25, "CSCI402", "Information Technology")
    professor4 = Professor("Mr Pool", 29, "BA403", "Business")

    university.add_professor(professor1)
    university.add_professor(professor2)
    university.add_professor(professor3)
    university.add_professor(professor4)

    professor1.assign_course(course1)
    professor2.assign_course(course2)
    professor3.assign_course(course3)
    professor4.assign_course(course4)

    student1.enrol(course1)
    student2.enrol(course1)
    student4.enrol(course1)

    student1.drop(course1)

    student4.enrol(course1)

    print(university)


demo()
