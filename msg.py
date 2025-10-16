import pyautogui
import time

message = "I LOVE desi songs"  # Your message
count = 10  # Number of times to send

time.sleep(5)  # Gives you time to switch to the messaging app

for i in range(count):
    pyautogui.typewrite(message)  # Type the message
    pyautogui.press("enter")  # Press Enter to send
    time.sleep(0.5)  # Short delay to avoid spamming too fast

print("Messages sent successfully!")

