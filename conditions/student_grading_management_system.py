
# Student Grading Management System

print("======================================")
print("  Student Grading Management System   ")
print("======================================")

stu_name = str(input("Enter student name here: "))
stu_roll_no = int(input("Enter roll no: "))
marks_english = float(input("Enter obtained marks in English out 100: "))
marks_math = float(input("Enter obtained marks in Math out 100: "))
marks_computer = float(input("Enter obtained marks in Computer out 100: "))
marks_urdu = float(input("Enter obtained marks in Urdu out 100: "))
marks_arabic = float(input("Enter obtained marks in Arabic out 100: "))

total_marks = 500

# Marks validation
if (0 <= marks_english <= 100 and
    0 <= marks_math <= 100 and
    0 <= marks_computer <= 100 and
    0 <= marks_urdu <= 100 and
    0 <= marks_arabic <= 100):

    total = marks_english + marks_math + marks_computer + marks_urdu + marks_arabic

    percentage = total / 5

    # Grade calculation
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    print("\n===== RESULT =====")

    print("Grade:", grade)

    # Highest marks
    if (marks_english >= marks_math and marks_english >= marks_computer and
        marks_english >= marks_urdu and marks_english >= marks_arabic):
        print("Highest marks in English:", marks_english)

    elif (marks_math >= marks_english and marks_math >= marks_computer and
          marks_math >= marks_urdu and marks_math >= marks_arabic):
        print("Highest marks in Math:", marks_math)

    elif (marks_computer >= marks_english and marks_computer >= marks_math and
          marks_computer >= marks_urdu and marks_computer >= marks_arabic):
        print("Highest marks in Computer:", marks_computer)

    elif (marks_urdu >= marks_english and marks_urdu >= marks_math and
          marks_urdu >= marks_computer and marks_urdu >= marks_arabic):
        print("Highest marks in Urdu:", marks_urdu)

    else:
        print("Highest marks in Arabic:", marks_arabic)

    # Lowest marks
    if (marks_english <= marks_math and marks_english <= marks_computer and
        marks_english <= marks_urdu and marks_english <= marks_arabic):
        print("Lowest marks in English:", marks_english)

    elif (marks_math <= marks_english and marks_math <= marks_computer and
          marks_math <= marks_urdu and marks_math <= marks_arabic):
        print("Lowest marks in Math:", marks_math)

    elif (marks_computer <= marks_english and marks_computer <= marks_math and
          marks_computer <= marks_urdu and marks_computer <= marks_arabic):
        print("Lowest marks in Computer:", marks_computer)

    elif (marks_urdu <= marks_english and marks_urdu <= marks_math and
          marks_urdu <= marks_computer and marks_urdu <= marks_arabic):
        print("Lowest marks in Urdu:", marks_urdu)

    else:
        print("Lowest marks in Arabic:", marks_arabic)

    # Student Report
    print("\n===== STUDENT REPORT =====")

    print("Name:", stu_name)
    print("Roll No:", stu_roll_no)
    print("English:", marks_english)
    print("Maths:", marks_math)
    print("Computer:", marks_computer)
    print("Urdu:", marks_urdu)
    print("Arabic:", marks_arabic)
    print("Total:", total, "/", total_marks)
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)

else:
    print("Invalid marks! Enter marks between 0 and 100.")
