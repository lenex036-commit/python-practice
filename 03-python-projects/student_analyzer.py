students = [
    {"name": "Alex", "marks": 75},
    {"name": "Brian", "marks": 62},
    {"name": "Carol", "marks": 88},
    {"name": "David", "marks": 54},
    {"name": "Eva", "marks": 91}
]
highest_marks=0
lowest_marks=100
lowest_student=""
highest_student=""
total_marks=0

def find_highest(students):
    marks = []

    for student in students:
        marks.append(student["marks"])

    highest_marks = max(marks)

    for student in students:
        if student["marks"] == highest_marks:
            highest_student = student["name"]

    return highest_student, highest_marks


def calculate_average(students):
    total_marks = 0

    for student in students:
                total_marks = total_marks + student["marks"]

    average = total_marks / len(students)
    return average
        
def calculate_grade(marks):

    if marks >= 80:
      return "A"
    elif marks >= 70:
      return "B"
    elif marks >= 60:
      return "C"
    elif marks >= 50:
      return "D"
    else:
     return "F"

    #Main student loop
for student in students:
    total_marks=total_marks + student["marks"]
    if student["marks"]>highest_marks:
        highest_marks=student["marks"]
        highest_student=student["name"]

    if student["marks"]<lowest_marks:
        lowest_marks=student["marks"]
        lowest_student=student["name"]

    grade = calculate_grade(student["marks"])
    print(student["name"], ":", grade)


print("AVERAGE MARKS:",calculate_average(students))
print("TOP STUDENT:",highest_student)
print("HIGHEST_MARKS:",highest_marks)
print("LOWEST MARKS:",lowest_marks)
print("LOWEST STUDENT:",lowest_student)
