# class student:
#     def __init__(self,name, gpa):
#         self.name = name #store the value into THIS object's name.
#         self.gpa = gpa
#
#     def is_honours(self ):
#         if self.gpa >= 3.4 :
#             return "Is honours"
#         else :
#             return "Is not honours"
#
#     # def is_honours(self):
#     #     return self.gpa >= 3.5 That method returns a Boolean value (True or False).
#     #
#
#     def __repr__(self): #   __repr__ usually converts an object’s data into a readable string representation for output/debugging.
#         return f'Student: {self.name}, GPA: {self.gpa}'
#
# lasha = student(name="lasha", gpa=3.5)
# nuca = student(name="nuca", gpa=3.1)
#
# print(lasha)
# print(lasha.is_honours())
# print(nuca.is_honours())
#


class Mobile:
    def __init__(self, name,price):
        self.name=name
        self.price=price

    def __repr__(self):
        return f'{self.name} {self.price}'

    def __ge__(self, other):  #greater than or equal
        return self.price>=other.price

    def __add__(self, other):
        return Mobile(
            name = self.name[0] + other.name[0], # igebs sityvis 1 asos
            price = (self.price + other.price) // 2  #Removes decimals anu 5 gayofili orze = 2 da ara 2.5
        )
    def __call__(self):
        return f'I am {self.name}' ## Makes object callable like function.

samsung = Mobile("samsung",700)
iphone = Mobile("iphone",600)
mixed = samsung + iphone # __add__
print(samsung, iphone) # __repr__
print(samsung>=iphone) # __ge__
print(mixed) #__add__ - is gamotana
print(samsung()) #__call__

