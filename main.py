
import matplotlib.pyplot as plt


# Subject Class
class Subject:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


# Student Class
class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.subjects = []

    # Add subject
    def add_subject(self, subject):
        self.subjects.append(subject)

    # Calculate total
    def calculate_total(self):
        return sum([subject.marks for subject in self.subjects])

    # Calculate average using List Comprehension
    def calculate_average(self):
        scores = [subject.marks for subject in self.subjects]
        return sum(scores) / len(scores) if scores else 0

    # Calculate grade
    def calculate_grade(self):
        average = self.calculate_average()

        if average >= 90:
            return "A+"
        elif average >= 80:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        else:
            return "Fail"

    # Display Report Card
    def display_report(self):
        print("\n===================================")
        print("       STUDENT REPORT CARD")
        print("===================================")

        print("Student Name :", self.name)
        print("Roll Number  :", self.roll_no)

        print("\nSubject-wise Marks:")

        for subject in self.subjects:
            print(subject.name, ":", subject.marks)

        print("-----------------------------------")
        print("Total Marks  :", self.calculate_total())
        print("Average      :", round(self.calculate_average(), 2))
        print("Grade        :", self.calculate_grade())
        print("===================================")

    # Generate Bar Chart and Line Chart
    def generate_chart(self):

        subjects = [subject.name for subject in self.subjects]
        marks = [subject.marks for subject in self.subjects]

        # Bar Chart
        plt.figure(figsize=(8, 5))
        plt.bar(subjects, marks)
        plt.title("Student Subject Performance - Bar Chart")
        plt.xlabel("Subjects")
        plt.ylabel("Marks")
        plt.ylim(0, 100)
        plt.grid(axis="y")
        plt.tight_layout()
        plt.savefig("bar_chart.png")
        plt.show()
        plt.close()

        # Line Chart
        plt.figure(figsize=(8, 5))
        plt.plot(subjects, marks, marker="o")
        plt.title("Student Performance Analysis - Line Chart")
        plt.xlabel("Subjects")
        plt.ylabel("Marks")
        plt.ylim(0, 100)
        plt.grid(True)
        plt.tight_layout()
        plt.savefig("line_chart.png")
        plt.show()
        plt.close()


# Main Program
print("STUDENT REPORT CARD GENERATOR")

name = input("\nEnter Student Name: ")
roll_no = input("Enter Roll Number: ")

student = Student(name, roll_no)

number = int(input("Enter Number of Subjects: "))

for i in range(number):

    print("\nSubject", i + 1)

    subject_name = input("Enter Subject Name: ")
    marks = float(input("Enter Marks (0-100): "))

    if marks < 0 or marks > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        exit()

    subject = Subject(subject_name, marks)
    student.add_subject(subject)


# Display Report Card
student.display_report()

# Generate Both Charts
student.generate_chart()

print("\nReport Card Generated Successfully!")
