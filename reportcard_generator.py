import os

# Create folder to store reports if not exists
if not os.path.exists("reports"):
    os.makedirs("reports")

# Base class Person
class Person:
    def __init__(self, name):
        self.name = name

# Student class inherits from Person
class Student(Person):
    def __init__(self, name, roll, marks):
        super().__init__(name)
        self.roll = roll
        self.marks = marks  # dictionary of subject: marks

    def total_marks(self):
        return sum(self.marks.values())

    def average_marks(self):
        return self.total_marks() / len(self.marks)

    def calculate_grade(self):
        avg = self.average_marks()
        if avg >= 90:
            return "A+"
        elif avg >= 80:
            return "A"
        elif avg >= 70:
            return "B+"
        elif avg >= 60:
            return "B"
        else:
            return "F"

    def generate_report(self):
        report = f"Student Name: {self.name}\n"
        report += f"Roll Number: {self.roll}\n\n"
        report += "Marks:\n"
        for subject, mark in self.marks.items():
            report += f"{subject}: {mark}\n"
        report += f"\nTotal Marks: {self.total_marks()}\n"
        report += f"Average Marks: {self.average_marks():.2f}\n"
        report += f"Grade: {self.calculate_grade()}\n"
        return report

    def save_report(self):
        filename = f"reports/{self.roll}_{self.name}.txt"
        with open(filename, "w") as f:
            f.write(self.generate_report())
        print(f"Report saved as {filename}")

def main():
    try:
        print("Enter Student Details")
        name = input("Name: ")
        roll = input("Roll Number: ")

        subjects = ["Math", "Science", "English"]
        marks = {}

        for subject in subjects:
            score = float(input(f"Enter marks for {subject} (0-100): "))
            if score < 0 or score > 100:
                raise ValueError("Marks must be between 0 and 100")
            marks[subject] = score

        student = Student(name, roll, marks)

        print("\n--- Student Report Card ---")
        print(student.generate_report())

        student.save_report()

    except ValueError as err:
        print("Error:", err)

if __name__ == "__main__":
    main()
