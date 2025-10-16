def find_number_of_combination(number_of_flavours):
    total_combination=0
    import math
    x=math.factorial(number_of_flavours)
    for r in range(number_of_flavours+1):
        y=math.factorial(r)
        z=math.factorial(number_of_flavours-r)
        combination=x/(y*z)
        total_combination+=combination
    return total_combination

number_of_combination=find_number_of_combination(6)
print(number_of_combination)