class point:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
    def __str__(self):
        return "({},{})".format(self.x,self.y)
    
n1,n2 = eval(input("Enter the coordinates of the point:"))
obj=point(n1,n2)
print("The point is:",obj)