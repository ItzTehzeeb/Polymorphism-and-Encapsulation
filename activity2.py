#making private attributes

class Computer:

    def __init__(self):
        self.__maxprice = 900

    def sell(self):
        print("Selling price: {}".format(self.__maxprice))

    def setMaxPrice(self, price):
        self.__maxprice = price

#You can't change the max price through object
c = Computer()
c.sell()

c.__maxprice = 1200
c.sell()  #Trust me, it won't work :(

#but...
c.setMaxPrice(1200)
c.sell() #It works now, YAY!