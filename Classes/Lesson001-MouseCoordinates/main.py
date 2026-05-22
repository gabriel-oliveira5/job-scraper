import pyautogui
import time
import pyautogui

print(pyautogui.size())
while True:
    posicao = pyautogui.position()  # Captura posição atual do mouse

    print("X =", posicao.x) # Mostra coordenada X
    print("Y =", posicao.y) # Mostra coordenada Y

    time.sleep(1) #Mostra a cada 1 segundo