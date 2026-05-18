class GradeSystem:
    def calculate_grade(self, marks):
        if not isinstance(marks, (int, float)):
            raise TypeError("Marks must be a number.")

        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100.")

        if marks >= 90:
            return "A+"
        elif marks >= 80:
            return "A"
        elif marks >= 70:
            return "B"
        elif marks >= 60:
            return "C"
        elif marks >= 50:
            return "D"
        else:
            return "F"


if __name__ == "__main__":
    gs = GradeSystem()
    marks = float(input("Enter marks: "))
    print("Grade:", gs.calculate_grade(marks))
