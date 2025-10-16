import random

while True:
    print("1.ROCK,2.SCISSORS, 3.PAPER")
    user_input= int(input("enter number "))

    while user_input>3 or user_input<1:
        user_input=int(input("please enter number between 1-3"))

    if user_input==1:
        user_input_choice='rock'
    elif user_input==2:
        user_input_choice='scissors'
    else:
        user_input_choice='paper'

    print("user has selected",user_input_choice)
    
    device_choice=random.randint(1,3)
    while user_input==device_choice:
          device_choice=random.randint(1,3)

    if device_choice==1:
        device_input_choice='rock'
    elif device_choice==2:
        device_input_choice='scissors'
    else:
        device_input_choice='paper'

    print("Device has selected",device_input_choice)

    if(user_input==1 and device_choice==2) or (user_input==2 and device_choice==1):
        print("Rock wins")
        result='rock'
    elif(user_input==1 and device_choice==3) or (user_input==3 and device_choice==1):
        print("paper wins")
        result='paper'
    else:
        print("scissor wins")
        result='scissor'

    if user_input_choice== result:
        print("user wins the game")
    else:
        print("device wins game")

    print("would you like to play again?")
    print("Y for yes and N for no")
    rematch=input()
    if rematch=='n' or rematch=='N' :
        break

print("thank you for playing")