#asked in TCS and INFOSYS
p=int(input("enter starting range:"))
q=int(input("enter starting range:"))
h=[]
for x in range(p,q):
    if x>1:
        for i in range(2,x):
          if(x%i)==0:
            break
        else:
            print(x,end=" ")
            h.append(x)
print("length is",(len(h)))
length=len(h)
mid=length//2
print("the list is",h)
print("sum of 2 middle num is",h[mid]+h[mid-1])