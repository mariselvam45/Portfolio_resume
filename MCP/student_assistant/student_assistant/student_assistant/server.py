from students import students

def get_marks(student_name):

    student_name = student_name.lower()

    if student_name in students:
        return students[student_name]

    return "Student not found"