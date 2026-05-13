from fontTools.diff.color import reset


def greet (name):
    print("Hello " + name)

greet("Lasha")
greet("Gio")


def BMICALCULATOR(weight:float, height:float):
    BMI = weight/(height**2)
    return BMI

BMI = BMICALCULATOR(200,185.2)
print(f'BMI = {BMI:.3f}') #amrgvalebs ramden cifrsac mivuwert nolis shemdeg



def say_hello(name):
    print(f'Hello {name}')

def add(a,b):
    return a+b

result = add(10,20)
print(result)

def greet(name, greeting = "Hello"):
    print(f"{greeting} {name}")

greet("Lasha")
greet("Gio")