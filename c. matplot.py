import matplotlib.pyplot as plt

student_name = [" sanjay", "Rahul", "Karan", "Wasim", "Ramesh", "Ajay", "Priya"]
student_marks = [75, 45, 80, 28, 55, 78, 69]

marks_per = []
for x in student_marks:
    res = (x / 50) * 100
    marks_per.append(res)

print(marks_per)

def line__chart_of_student_and_marks():
    plt.plot(student_name, student_marks)
    plt.title("Students Marks Graph")
    plt.xlabel("Students Names")
    plt.ylabel("Students Names")
    plt.show()


line__chart_of_student_and_marks()

def per_bar_chart():
    plt.bar(student_name, marks_per)
    plt.title("Student percentage Graph")
    plt.xlabel("Students Name")
    plt.ylabel("Students Percentage")
    plt.show()


per_bar_chart()
