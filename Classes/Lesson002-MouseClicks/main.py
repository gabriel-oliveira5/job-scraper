import pyautogui
import time


for i in range(5, 0, -1):
    print (i)
    time.sleep(1)

print ('Automation completed!')
time.sleep(1)

# Move the mouse to the selected coordinates
pyautogui.moveTo(1267, 15)

# Click on the selected coordinates
pyautogui.click()