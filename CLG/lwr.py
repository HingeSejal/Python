str1=input()
a=""
b=""
for i in str1:
    if i.islower():
        a+=i
    else:
        b+=i
new=a+b
print(new)
