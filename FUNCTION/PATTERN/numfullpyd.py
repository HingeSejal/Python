p=1
for i in range(1,5):
    for j in range(1,8):
        if j>=5-i and j<=3+i:
             print(p,end="")
             p=p+1
        else:
            print(" ",end="")
    print()
    p=1  

'''1   
  123
 12345
1234567'''