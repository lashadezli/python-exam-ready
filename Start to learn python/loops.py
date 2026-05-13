grades = [85, 90, 78, 92]
for grade in grades:
    print(grade)

for i in range(5):
    print(i)

for i in range(1, 13):
    print(f"Month {i}")


students = [3.9, 2.1, 3.5, 1.8, 3.7]

for gpa in students:
    if gpa >= 3.9 :
        print(f"{gpa} good")
    elif gpa >= 2.1 :
        print(f"{gpa} bad")
    else:
        print(f"{gpa} very bad")

count = 0
while count <5 :
    print(count)
    count = count + 1 # MUST update, or loop runs forever!