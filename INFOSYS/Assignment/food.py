def calculate_bill_amount(food_type,quantity_ordered,distance_in_kms):
    bill_amount=0
    if((quantity_ordered<1)|(distance_in_kms<=0)):
       return -1
    if(food_type=="V"):
        bill_amount=120*quantity_ordered
        if(0<distance_in_kms<=3):
          return bill_amount
        elif(3<distance_in_kms<=6):
          return bill_amount+(distance_in_kms-3)*3
        else:
          return bill_amount+((distance_in_kms-6)*6)+9
    elif(food_type=="N"):
        bill_amount=150*quantity_ordered
        if(distance_in_kms<=3):
          return bill_amount
        elif(3<distance_in_kms<=6):
          return bill_amount+(distance_in_kms-3)*3
        elif(distance_in_kms>6):
          return bill_amount+((distance_in_kms-6)*6)+9
        else:
           return -1
    else:
           return -1
      
bill_amount=calculate_bill_amount("N",2,0)
print(bill_amount)