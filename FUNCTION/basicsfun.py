''''def fun1(x,y,z=0):
    print(x+y+z)
fun1(22,22,55)  
fun1(20,40) '''

''''def fun1():
    print("journey to west")
fun1()'''

def fun1(*p):
    p=list(p)
    print(p,type(p))
fun1(34,56,32,54,66,90,78,9)

#variable length keyword arguement
def fun(**k):
    print(k,type(k))
fun1(sejal=43,hero=65,aarav=89)
fun1(name="Sejal",age="18",height="175",roll="54")