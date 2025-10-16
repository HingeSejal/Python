#new method
x,y,z=input("enter a date:").split('/')
print(x,y,z)
#OR
x,y,z=[int(i) for i in input("enter 3 num").split()]
print(x,y,z,type(x))
#OR
x,y,z=[eval(g) for g in input("enter 3 data").split()]
print(x,y,z,type(x))
#OR
t1=list([eval(g) for g in input("enter a data").split()])
print(t1,type(t1))

x=eval(input("enter first number"))
y=eval(input("enter second number"))
print(x,type(x))
print(x,y) 
#eval converts whatever type of data is given



