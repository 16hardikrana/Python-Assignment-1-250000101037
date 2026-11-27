marks = []
for i in range(5):
    value = float(input(f"Enter marks for subject {i + 1}: "))
    marks.append(value)
total = sum(marks)
average = total / 5
print("Total:", total)
print("Average:", average)
