def display(num):
    if(num%3==0):
       message="Zip"
    elif(num%5==0):
       message="zap"
    elif(num%5==0 and num%3==0):
       message="Zoom"
    else:
       message="invalid"
 
    return message

#Provide different values for num and test your program
message=display(10)
print(message)