# Create separate functions for:
# - Calculating total marks.
# - Calculating average marks.
# - Calculating grade.
# - Displaying the student result.

eng = float(input("Enter your English marks: "))
math = float(input("Enter your Math marks: "))
phy = float(input("Enter your Physics marks: "))
chem = float(input("Enter your Chimestry marks: "))
comp = float(input("Enter your Computer marks: "))

def total(eng,math,comp,phy,chem):
    total_marks = eng + math + phy + chem + comp
    return total_marks

def average(total):
    avg = total / 5
    return avg

def grade(avg):
    if avg >= 90:
        return "Grade A+"
    elif avg >= 80:
        return "Grade A"
    elif avg >= 70:
        return "Grade B"
    elif avg >= 60:
        return "Grade C"
    elif avg >= 50:
        return "Grade D"
    else:
        return "Grade F"

def display_result():
    total_marks = total(eng, math, comp, phy, chem)
    avg = average(total_marks)
    student_grade = grade(avg)

    print(f"Marks in English: {eng}")
    print(f"Marks in Math: {math}")
    print(f"Marks in Physics: {phy}")
    print(f"Marks in Chemistry: {chem}")
    print(f"Marks in Computer: {comp}")
    print(f"Total Marks: {total_marks}/500")
    print(f"Average of Marks: {avg:.2f}")
    print(f"Grade: {student_grade}")
display_result()