import pyautogui
import time

# Start countdown before automation
for i in range(3, 0, -1):
    print(i)
    time.sleep(1)

# Open Windows search
pyautogui.moveTo(211, 1027, duration=2)
pyautogui.click()

# Type application name
pyautogui.write("Blo", interval=0.5)

# Wait for search results to load
time.sleep(2)

# Open Notepad
pyautogui.moveTo(490, 630, duration=2)
pyautogui.click()

# Wait for Notepad to open
time.sleep(2)

# Type first message
pyautogui.write("Hello World!", interval=0.2)

# Create a new line
pyautogui.press("enter")

# Type text to be deleted
pyautogui.write("Delete this", interval=0.2)

# Delete text using backspace
pyautogui.press("backspace", presses=11, interval=0.2)

# Display completion message
print("Automation completed")