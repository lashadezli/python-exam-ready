

# gpa= 2
# if gpa >= 3.5 :
#     print("good gpa")
# elif gpa>=2.5 :
#     print("bad gpa")
# else :
#     print("danger gpa")
#
#
# a = 10
# a == 10   # True  — is equal?  (== not =)
# a != 5    # True  — not equal?
# a >  5    # True  — greater than?
# a >= 10   # True  — greater or equal?
# a <  20   # True  — less than?
#


age = 21
gpa = 3.8

if age>=18 and gpa>=1.5 : # BOTH must be True
    print("Scolarship avaialable")
if age>= 21 or gpa >= 4.0:  # at least ONE must be True
    print("qualifies")
if not (age <18) :   # flips True to False
    print("adult")