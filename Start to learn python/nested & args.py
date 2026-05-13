def total(*numbers): # * means "any number of values"
    result = 0
    for n in numbers:
        result = result  +n
    return result

print(total(10,20))
print(total(10,20,30))

def outer(x):
    def inner(y):           # defined INSIDE outer
        return x + y        # can use x from outer!
    return inner           # returns the inner function itself

add5 = outer(5)             # add5 is now the inner function
print(add5(3))              # 8 = 5+3


def student_info(**details):
    for key, value in details.items():
        print(f"{key}: {value}")  #key : value

student_info(name="Lucy",gpa = 3.8, sex = 5, year = 2020)