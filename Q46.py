marks = []
for i in range(5):
    value = float(input(f"Enter marks for subject {i + 1}: "))
    marks.append(value)
print("Total marks:", sum(marks))
