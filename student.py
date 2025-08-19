class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = {}

    def add_grade(self, subject, grade):
        self.grades[subject] = grade
    
    def calculate_gpa(self):
        if not self.grades:
            return 0.0
        
        total = sum(self.grades.values())
        count = len(self.grades)
        gpa = total / count
        return round(gpa, 2)
    
    def print_info(self):
        print(f"Student Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print("Grades: ")
        if not self.grades:
            print(" No grades available.")
        else:
            for subject, grade in self.grades.items():
                print(f" {subject}: {grade}")
        print(f"GPA: {self.calculate_gpa()}")



s1 = Student("Abel Tesfaye", "ET123")
s1.add_grade("Math", 92)
s1.add_grade("Physics", 87)
s1.print_info()
