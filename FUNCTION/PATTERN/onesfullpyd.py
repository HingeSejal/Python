p=1
for i in range(1,5):
    for j in range(1,8):
        if j>=5-i and j<=3+i:
             print(p,end="")            
        else:
            print(" ",end="")
    print()

''''' 
   1   
  111
 11111
1111111'''