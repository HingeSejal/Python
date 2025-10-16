def find_sum_of_digits(number):
    sum_of_digits=0
    for digit in str(number):
        sum_of_digits+=int(digit)
    return sum_of_digits
sum_of_digits=find_sum_of_digits(123)
print("Sum of digits:",sum_of_digits)
                                          