# Question 2 - Student Marks Analysis

marks = [78, 35, 92, 40, 61]
marks_tuple = tuple(marks)

print("List:", marks)
print("List type:", type(marks))

print("Tuple:", marks_tuple)
print("Tuple type:", type(marks_tuple))

print("Highest mark:", max(marks))
print("Lowest mark:", min(marks))

count = 0

if marks[0] >= 40:
    count = count + 1
if marks[1] >= 40:
    count = count + 1
if marks[2] >= 40:
    count = count + 1
if marks[3] >= 40:
    count = count + 1
if marks[4] >= 40:
    count = count + 1

print("Students who scored 40 or more:", count)

valid = (marks[0] >= 0 and marks[0] <= 100 and
         marks[1] >= 0 and marks[1] <= 100 and
         marks[2] >= 0 and marks[2] <= 100 and
         marks[3] >= 0 and marks[3] <= 100 and
         marks[4] >= 0 and marks[4] <= 100)

print("Are all marks valid?", valid)


marks[0] = 80
print("List after changing:", marks)

