# Problem 4: Student Attendance System
# Methods to mark present or absent and track attendance.

class Student:
    def __init__(self, name):
        self.name = name
        self.attendance = None

    def mark_present(self):
        self.attendance = "Present"

    def mark_absent(self):
        self.attendance = "Absent"

s = Student("Alex")
s.mark_present()
print(s.attendance)  # Expected: Present
