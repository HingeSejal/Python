k1=[11,22,43,22,32,33]
l=len(k1) #measure length
x=0
while(x<l):
    print(k1[x]) #print array
    x=x+1

#second method
x=[11,22,33,44,55]
for i in x:
    print(i) 

#to print 7th num only
x=[11,22,33,44,55]
print(x[4])

#diff functions
x=[11,22,91,44,55]
x.sort() #ascending
x.reverse()
x.remove(22)
x.append(65) #to add at last
x.clear() #empty list
x.insert(1,45)
for i in x:
    print(i)
del x
print(help(list))

#list
s="gaurav"
print(s[0]) #0th letter
print(s[1:5:]) #index 1 to 5 value
print(s) #name
print(s[-1::-1]) #reverse
print(s[-1::]) #last num

#new method tuple
t1=1,2,34,4
t2=list(t1)
print(t2) #[1,2,34,4]
t1=tuple(t2) #ekbar likhne k baad can't change
print(t1)#(1,2,34,4)


