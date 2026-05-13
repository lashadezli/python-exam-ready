name = " lasha"
age = 21
gap = 3.8
active = True

# print(type(name))
# print(type(age))


#List ordered, can change, allows duplicates
grades = [80,90,78,92]
# print(grades[0])
# print(grades[-1])
grades.append(88)
#
# print(grades)

#Tuple - like list but cannot be chasnged
coords =(41.7,44,8)
print(coords)
print(type(coords))


age_text = "21"
age_num = int(age_text)
gpa_text = str(3.8)
pi = float("3.14")

print(age_text, age_num, gpa_text, pi)