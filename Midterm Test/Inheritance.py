class Rectangle:
    def __init__(self, width, height):
        self.width = width      # stores rectangle width inside object
        self.height = height    # stores rectangle height inside object

    def area(self):
        return self.width * self.height   # returns width × height


class Square(Rectangle):  # Square inherits everything from Rectangle

    def __init__(self, width):

        # super() calls Rectangle's __init__
        # becomes Rectangle.__init__(self, width, width)

        # we pass width twice because square sides are equal

        super().__init__(width, width)


class Prism(Square, Rectangle):

    def __init__(self, width, height):

        # super() goes to Square first
        # because Square is first inherited class

        super().__init__(width)

        # after this line object currently contains:
        # self.width = 20
        # self.height = 20
        #
        # because Square did:
        # Rectangle.__init__(20,20)

        # NOW Prism changes height

        self.height = height

        # this overwrites previous height
        #
        # before:
        # self.height = square side
        #
        # after:
        # self.height = prism height


    def volume(self):

        # self.area() comes from Rectangle

        # Rectangle.area() does:
        # self.width * self.height

        # currently:
        # width = 20
        # height = 20

        # so area() returns:
        # 20 * 20 = 400

        # then:
        # 400 * self.height
        #
        # becomes:
        # 400 * 20

        return self.area() * self.height


myprism = Prism(width=20, height=20)

print(myprism.volume())   # 8000