# Student Marks Management Using Lists

names = []
marks = []

# Input names and marks of 10 students
for i in range(10):
    print("\nStudent", i + 1)

    name = input("Enter student name: ")
    mark = float(input("Enter student marks (0-100): "))

    while mark < 0 or mark > 100:
        print("Please enter marks between 0 and 100.")
        mark = float(input("Enter student marks: "))

    names.append(name)
    marks.append(mark)

# Calculate class average
average = sum(marks) / len(marks)

# Find topper and lowest scorer
highest = max(marks)
lowest = min(marks)

topper_index = marks.index(highest)
lowest_index = marks.index(lowest)

# Count students above average
above_average = 0

for mark in marks:
    if mark > average:
        above_average += 1

# Display results
print("\n----- Student Results -----")

print("Topper:", names[topper_index])
print("Topper Marks:", highest)

print("Lowest Scorer:", names[lowest_index])
print("Lowest Marks:", lowest)

print("Class Average:", round(average, 2))
print("Students Above Average:", above_average)
