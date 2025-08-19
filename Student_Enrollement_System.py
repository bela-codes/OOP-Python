class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.enrolled_courses = []

    def enroll(self, course):
        if course in self.enrolled_courses:
            print(f"{self.name} is already enrolled in {course.name}.")
        else:
            self.enrolled_courses.append(course)
            print(f"{self.name} has been enrolled in {course.name}.")
    
    def view_courses(self):
        if not self.enrolled_courses:
            print(f"{self.name} is not enrolled in any course.")
        else:
            print(f"Courses enrolled by {self.name}:")
            for course in self.enrolled_courses:
                print(f" - {course.code}: {course.name}")


class Course:
    def __init__(self, code, name, capacity):
        self.code = code
        self.name = name
        self.capacity = capacity
        self.students_enrolled = []

    def add_student(self, student):
        if student in self.students_enrolled:
            print(f"{student.name} is already enrolled in {self.name}.")
        elif len(self.students_enrolled) >= self.capacity:
            print(f"Cannot enroll {student.name}. {self.name} is at full capacity.")
        else:
            self.students_enrolled.append(student)
            student.enroll(self)
            print(f"{student.name} has been added to {self.name}.")
    
    def remove_student(self, student):
        if student in self.students_enrolled:
            self.students_enrolled.remove(student)
            student.enrolled_courses.remove(self)
            print(f"{student.name} has been removed from {self.name}.")
        else:
            print(f"{student.name} is not enrolled in {self.name}.")
    
    def display_info(self):
        print(f"Course Code: {self.code}")
        print(f"Course Name: {self.name}")
        print(f"Capacity: {self.capacity}")
        print(f"Enrolled Students ({len(self.students_enrolled)}):")
        for student in self.students_enrolled:
            print(f" - {self.name} (ID: {student.student_id})")


class EnrollmentSystem:
    def __init__(self):
        self.students = []  # List of Student objects
        self.courses = []   # List of Course objects

    def add_student(self, student):
        self.students.append(student)
        print(f"Student {student.name} (ID: {student.student_id}) added to the system.")

    def add_course(self, course):
        self.courses.append(course)
        print(f"Course {course.name} ({course.code}) added to the system.")

    def enroll_student_in_course(self, student_id, course_code):
        student = next((s for s in self.students if s.student_id == student_id), None)
        course = next((c for c in self.courses if c.code == course_code), None)

        if not student:
            print(f"Student with ID {student_id} not found.")
            return
        if not course:
            print(f"Course with code {course_code} not found.")
            return

        course.add_student(student)

    def display_all_courses(self):
        if not self.courses:
            print("No courses in the system.")
            return
        print("All Courses:")
        for course in self.courses:
            course.display_info()
            print("")

    def display_all_students(self):
        if not self.students:
            print("No students in the system.")
            return
        print("All Students:")
        for student in self.students:
            student.view_courses()
            print("")




# Create students
s1 = Student("Abel Tesfaye", "ST101")
s2 = Student("Bella Smith", "ST102")

# Create courses
c1 = Course("CS101", "Intro to CS", 2)
c2 = Course("MATH101", "Calculus I", 1)

# Create enrollment system
system = EnrollmentSystem()
system.add_student(s1)
system.add_student(s2)
system.add_course(c1)
system.add_course(c2)

# Enroll students
system.enroll_student_in_course("ST101", "CS101")
system.enroll_student_in_course("ST102", "CS101")
system.enroll_student_in_course("ST102", "MATH101")  # should work
system.enroll_student_in_course("ST101", "MATH101")  # should fail (capacity)

# Display info
system.display_all_courses()
system.display_all_students()
