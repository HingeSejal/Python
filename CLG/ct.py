letter=0
digits=0
special=0
str1=input()
for i in str1:
    if i.isalpha():
        letter+=1
    elif i.isdecimal():
        digits+=1
    else:
        special+=1
        
print("alphabet",letter)
print("DIGITS",digits)
print("SP.SYMBOL",special)