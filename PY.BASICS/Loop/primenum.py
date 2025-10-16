x=int(input("enter a number:"))
if x==1:
    print("not prime")
for i in range(2,x):
    if x%i!=0:
       print("it is prime num")
       break
    else:
        print("it is not prime num")
        break
    