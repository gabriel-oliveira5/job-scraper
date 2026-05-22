import pyautogui
import time

# Wait 5 seconds before starting
time.sleep(5)

try:
    # Search image on screen
    resultado = pyautogui.locateOnScreen(
        "images/chrome_icon.png",
        confidence=0.5
    )

    # Get image center
    centro = pyautogui.center(resultado)

    print(centro)

    # Move mouse to image
    pyautogui.moveTo(centro)

    # Click image
    pyautogui.click()

except pyautogui.ImageNotFoundException:
    print("Image not found")