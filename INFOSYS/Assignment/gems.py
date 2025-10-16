#lex_auth_012693795044450304151

def calculate_bill_amount(gems_list, price_list, reqd_gems,reqd_quantity):
    bill_amount=0
    for gem in reqd_gems:
        if gem in gems_list: 
            i1=gems_list.index(gem)
            i2=reqd_gems.index(gem)
            bill_amount+=(price_list[i1]*reqd_quantity[i2])
            if(bill_amount>30000) : 
               bill_amount-=0.05*bill_amount
        else:
            return -1
    return bill_amount

gems_list=["Emerald","Ivory","Jasper","Ruby","Garnet"]
price_list=[1760,2119,1599,3920,3999]
reqd_gems=["Ivory","Emerald","Garnet"]
reqd_quantity=[3,10,12]
bill_amount=calculate_bill_amount(gems_list, price_list, reqd_gems, reqd_quantity)
print(bill_amount)