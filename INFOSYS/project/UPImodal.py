p=2714
current_bal=10000
c=0
while(c!=3):
    c=c+1
    pin=int(input("enter a pin")) #f1
    if pin==p:
        print("correct pin")
        amount=int(input("enter amount to withdraw")) #f2       
        if amount<=current_bal:
             print("Transaction successful")   
        break
    else:
        print("incorrect pin")
else:
    print("card block") 