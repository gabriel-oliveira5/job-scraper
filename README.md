# Python Automation Lab

🇧🇷 [Leia em português](README.pt-BR.md)

A hands-on study repository where I learned desktop and web automation with Python. It starts with simple mouse and keyboard scripts and ends with a **job scraper** that collects developer job openings from [Programathor](https://programathor.com.br/jobs), saves them to a CSV file and emails the list through Gmail.

## Highlight: Programathor Job Scraper

[`Classes/Lesson005-JobScraper`](Classes/Lesson005-JobScraper)

What it does:

1. Opens Chrome with **Selenium** and loads the Programathor job board
2. Reads every job card on the page and extracts the job title
3. Saves the titles to [`vagas.csv`](Classes/Lesson005-JobScraper/vagas.csv)
4. Opens Gmail in the browser and uses **PyAutoGUI** image recognition to find the *Compose* button
5. Fills in the recipient and subject, pastes the job list with **Pyperclip** and sends the email

```
Programathor ──► Selenium scrapes job titles ──► vagas.csv
                                              └─► Gmail (PyAutoGUI) ──► email report
```

Sample output (`vagas.csv`):

```csv
Job Title
Desenvolvedor(a) Salesforce
Analista de Sistemas Sênior
Estágio de Produto e Operações [100% Remoto]
```

## Lessons

| Lesson | Topic | What I practiced |
|---|---|---|
| [001 - Mouse Coordinates](Classes/Lesson001-MouseCoordinates) | Reading the mouse position | `pyautogui.position()`, loops, `time.sleep()` |
| [002 - Mouse Clicks](Classes/Lesson002-MouseClicks) | Moving and clicking | `moveTo()`, `click()`, countdown with `range()` |
| [003 - Keyboard Automation](Classes/Lesson003-KeyboardAutomation) | Typing and special keys | `write()`, `press()`, opening Notepad from Windows search |
| [004 - Image Recognition](Classes/Lesson004-ImageRecognition) | Finding elements on screen by image | `locateOnScreen()`, `center()`, `confidence`, error handling |
| [005 - Job Scraper](Classes/Lesson005-JobScraper) | Web scraping + email automation | Selenium, CSV, PyAutoGUI, Pyperclip |

## Technologies

- Python 3
- Selenium + webdriver-manager
- PyAutoGUI (with OpenCV for image matching)
- Pyperclip
- CSV (standard library)

## How to run

Requirements: Python 3, Google Chrome and a desktop session (PyAutoGUI controls the real mouse and keyboard). The scripts were written on Windows; screen coordinates in lessons 002 and 003 match my screen and will need adjusting on yours.

```bash
git clone https://github.com/gabriel-oliveira5/Python-Automation-Lab.git
cd Python-Automation-Lab

pip install selenium webdriver-manager pyautogui opencv-python pyperclip
```

Run the job scraper from inside its folder, so it can find the reference images:

```bash
cd Classes/Lesson005-JobScraper
python main.py
```

> Be logged in to Gmail in your default browser before running. Change the recipient address in `main.py` to your own. Don't touch the mouse or keyboard while the script is sending the email.

## Project structure

```
Python-Automation-Lab/
├── Classes/
│   ├── Lesson001-MouseCoordinates/
│   ├── Lesson002-MouseClicks/
│   ├── Lesson003-KeyboardAutomation/
│   ├── Lesson004-ImageRecognition/
│   │   └── images/              # reference images for locateOnScreen
│   └── Lesson005-JobScraper/
│       ├── main.py              # scraper + email automation
│       ├── vagas.csv            # sample output
│       └── images/              # Gmail buttons used for image recognition
└── README.md
```

## Next steps

- Collect more fields per job (company, location, salary, link)
- Send the email through the Gmail API or SMTP instead of controlling the screen
- Wait for page elements with `WebDriverWait` instead of fixed `time.sleep()`
- Add a `requirements.txt`

## Author

**Gabriel Oliveira** · [GitHub](https://github.com/gabriel-oliveira5)
