import pyautogui
import time

base_message = "LOVE"  # Fixed part of the message
variations = ["desi beats", "Bollywood songs", "Punjabi music", "classical tunes", "folk vibes"]  # Variations
count = len(variations)  # Number of messages

time.sleep(5)  # Gives you time to switch to the messaging app

for i in range(count):
    message = f"{base_message} {variations[i]}"  # Construct message dynamically
    pyautogui.typewrite(message)  # Type the message
    pyautogui.press("enter")  # Press Enter to send
    time.sleep(0.5)  # Short delay to avoid spamming too fast

print("Messages sent successfully!")
