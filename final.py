marks = [58, 94, 45, 88, 62, 21, 71, 85, 50, 98, 35, 68, 82, 55, 70, 91, 38, 65, 80, 52]

total_students = len(marks)
highest_marks = max(marks)
lowest_marks = min(marks)
average_marks = round(sum(marks) / total_students, 2)

passed = len([m for m in marks if m >= 40])
failed = len([m for m in marks if m < 40])
exact_hundred = marks.count(100)
pass_percentage = round((passed / total_students) * 100, 2)

sorted_marks = sorted(marks)
desc_marks = sorted(marks, reverse=True)

unique_marks = sorted(set(marks))
second_highest = unique_marks[-2]
second_lowest = unique_marks[1]

all_passed = all(m >= 40 for m in marks)
any_failed = any(m < 40 for m in marks)

grade_a = len([m for m in marks if m >= 90])
grade_b = len([m for m in marks if 80 <= m <= 89])
grade_c = len([m for m in marks if 70 <= m <= 79])
grade_d = len([m for m in marks if 60 <= m <= 69])
grade_e = len([m for m in marks if 40 <= m <= 59])
grade_f = len([m for m in marks if m < 40])

print("Total Students:", total_students)
print("Highest Marks:", highest_marks)
print("Lowest Marks:", lowest_marks)
print("Average Marks:", average_marks)
print("Passed:", passed)
print("Failed:", failed)
print("Students with 100 Marks:", exact_hundred)
print("Pass Percentage:", str(pass_percentage) + "%")

print("Sorted Marks (Ascending):", sorted_marks)
print("Sorted Marks (Descending):", desc_marks)
print("Second Highest Marks:", second_highest)
print("Second Lowest Marks:", second_lowest)
print("All Students Passed:", all_passed)
print("Any Student Failed:", any_failed)

print("Grade A:", grade_a, "Students")
print("Grade B:", grade_b, "Students")
print("Grade C:", grade_c, "Students")
print("Grade D:", grade_d, "Students")
print("Grade E:", grade_e, "Students")
print("Grade F:", grade_f, "Students")

check_mark = int(input("Enter a mark to search: "))
if check_mark in marks:
    print(check_mark, "is present in the list.")
else:
    print(check_mark, "is not present in the list.")