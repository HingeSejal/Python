def add():
    x=int(input("enter 1st number:"))
    y=int(input("enter 2nd number:"))
    z=x+y
    print("addition is",z)
add()    

#second method
def add(p,q):   #formal para
    z=p+q
    print("addition is",z)
x=int(input("enter 1st number:"))
y=int(input("enter 2nd number:"))    
add(x,y) #actual para

#third method
def add(p,q):
    z=p+q
    return z
x=int(input("enter 1st number:"))
y=int(input("enter 2nd number:"))
result=add(x,y)
print("addition is",result)