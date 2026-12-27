#encapsulation - making private data (__a,__b)

class cap:
    __a = 25

    def __primethod(self):
        print("PRIVATE FUNCTION")

    def apple(self):
        print("PRIVATE VARI. VALUE:",self.__a)


ob = cap()
ob.apple()
ob.__a
ob.__primethod