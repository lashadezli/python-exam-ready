class BigPen:
    def __init__(self,length,width,color):
        self.__length=length
        self.__width=width
        self.__color=color

    def Pen_Price(self):
        price = self.__length * 50 + self.__width * 30

        if self.__color == "red":
            price+=10
        elif self.__color == "yellow":
            price+=12
        elif self.__color == "green":
            price+= 15

        return f"Final price of pen with color {self.__color} is {price}"

    @property
    def length(self):
        return self.__length

    @length.setter
    def length(self,length):
        self.__length=length

    @property
    def width(self):
        return self.__width

    @width.setter
    def width(self, width):
        self.__width = width

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, color):
        self.__color = color


p1 = BigPen(2,2,"green")
print(p1.Pen_Price())
