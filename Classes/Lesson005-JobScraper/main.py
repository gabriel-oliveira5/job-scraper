from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import webbrowser
import pyautogui
import time
import csv
import pyperclip


# Configure and start Chrome driver
driver = webdriver.Chrome(
    service=Service(
        ChromeDriverManager().install()
    )
)

# Open jobs website
driver.get(
    "https://programathor.com.br/jobs"
)

# Wait page load
time.sleep(3)

# Find all job cards
vagas = driver.find_elements(
    By.CLASS_NAME,
    "cell-list-content"
)

# Create CSV file
with open(

        "vagas.csv",

        # Write mode
        "w",

        # Avoid blank lines
        newline="",

        # Support special characters
        encoding="utf-8"

) as arquivo:

    # Create CSV writer object
    escritor = csv.writer(
        arquivo
    )

    # Create CSV header
    escritor.writerow(
        ["Job Title"]
    )

    # Store jobs
    job_list = []

    # Write all jobs into CSV
    for vaga in vagas:

        linhas = vaga.text.split(
            "\n"
        )

        titulo = linhas[0]

        print(
            titulo
        )

        print(
            "----------"
        )

        # Save title
        job_list.append(
            titulo
        )

        escritor.writerow(
            [titulo]
        )

# Close browser
driver.quit()

# Open Gmail
webbrowser.open(
    "https://mail.google.com"
)

# Wait page load
time.sleep(5)

# Find compose button
compose = pyautogui.locateOnScreen(

    "images/compose_button.png",

    confidence=0.6
)

# Get center position
x, y = pyautogui.center(
    compose
)

# Click compose button
pyautogui.click(
    x,
    y
)

time.sleep(2)

# Recipient
pyautogui.write(
    "gabriel.dev.demo@gmail.com"
)

time.sleep(1)

pyautogui.press(
    "tab"
)
# Go to subject
pyautogui.press(
    "tab"
)

# Subject
pyautogui.write(
    "Programathor Job Report"
)

time.sleep(1)

# Go to email body
pyautogui.press(
    "tab"
)

time.sleep(1)

# Convert jobs list into text
mensagem = "\n".join(
    job_list
)

# Copy jobs list
pyperclip.copy(
    mensagem
)

# Paste in email body
pyautogui.hotkey(
    "ctrl",
    "v"
)

time.sleep(1)
pyautogui.hotkey(
    "ctrl",
    "enter"
)
