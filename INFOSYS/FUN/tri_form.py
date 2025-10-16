def form_triangle(num1,num2,num3):
    #Do not change the messages provided below
    success="Triangle can be formed"
    failure="Triangle can't be formed"
    if(((num1+num2)<=num3)|((num1+num3)<=num2)|((num2+num3)<=num1)):
      return failure
    else:
      return success
num1=2
num2=3
num3=5
form_triangle(num1, num2, num3)