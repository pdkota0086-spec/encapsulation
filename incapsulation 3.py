class point:
    def __init__(self,x,y,z,a):
        self.x = x
        self.y = y
        self.z = z
        self.a = a

    def __str__ (self):
        return "( +{0} , -{1} , +{2} , -{3} )".format(self.x,self.y,self.z,self.a)

p5 = point(5,6,10,50)
print(p5)