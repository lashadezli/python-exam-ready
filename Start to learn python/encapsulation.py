class WaterCompany:
    def __init__(self,name,price):
        self.name = name
        self.__price=price #__aris daprivateba variables

    @property
    def myprice(self):         # getter — read the private value, makes it readable so we can set value after to it
        return self.__price

    @myprice.setter
    def myprice(self, price):  # setter — set WITH validation
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.__price=price

sno=WaterCompany("Sno",500)
sno.myprice = 3000
print(sno.myprice)
