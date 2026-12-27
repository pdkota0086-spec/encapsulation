class comp:
    def __init__(self):
        self.__maxprise = 500

    def sell(self):
        print(self.__maxprise)

    def setmaxprise(self):
        self.__maxprise = 2000

    def setlowprise(self):
        self.__maxprise = 200

ob = comp()
ob.sell()
ob.__maxprise = 2000
ob.sell()
ob.setmaxprise()
ob.sell()
ob.setlowprise()
ob.sell()