current_bal=10000
withdraw_money=int(input("enter amount to withdraw:"))

try:
    if(current_bal<withdraw_money):
        raise ValueError()
    current_bal=current_bal-withdraw_money
    print("Money sent")
    print("current Bal is",current_bal)
except ValueError:
    print("Insufficient balance")
    print("current bal is",current_bal)
finally:
    print("bye")

        