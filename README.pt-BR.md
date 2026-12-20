# Python Automation Lab

🇺🇸 [Read in English](README.md)

Repositório de estudos onde aprendi automação de desktop e web com Python. Começa com scripts simples de mouse e teclado e termina com um **job scraper** que coleta vagas de desenvolvedor do [Programathor](https://programathor.com.br/jobs), salva num arquivo CSV e envia a lista por e-mail pelo Gmail.

## Destaque: Job Scraper do Programathor

[`Classes/Lesson005-JobScraper`](Classes/Lesson005-JobScraper)

O que ele faz:

1. Abre o Chrome com **Selenium** e carrega a página de vagas do Programathor
2. Lê cada card de vaga da página e extrai o título
3. Salva os títulos em [`vagas.csv`](Classes/Lesson005-JobScraper/vagas.csv)
4. Abre o Gmail no navegador e usa reconhecimento de imagem do **PyAutoGUI** para achar o botão *Escrever*
5. Preenche destinatário e assunto, cola a lista de vagas com **Pyperclip** e envia o e-mail

```
Programathor ──► Selenium coleta os títulos ──► vagas.csv
                                             └─► Gmail (PyAutoGUI) ──► e-mail com o relatório
```

Exemplo de saída (`vagas.csv`):

```csv
Job Title
Desenvolvedor(a) Salesforce
Analista de Sistemas Sênior
Estágio de Produto e Operações [100% Remoto]
```

## Aulas

| Aula | Tema | O que pratiquei |
|---|---|---|
| [001 - Mouse Coordinates](Classes/Lesson001-MouseCoordinates) | Ler a posição do mouse | `pyautogui.position()`, loops, `time.sleep()` |
| [002 - Mouse Clicks](Classes/Lesson002-MouseClicks) | Mover e clicar | `moveTo()`, `click()`, contagem regressiva com `range()` |
| [003 - Keyboard Automation](Classes/Lesson003-KeyboardAutomation) | Digitar e usar teclas especiais | `write()`, `press()`, abrir o Bloco de Notas pela busca do Windows |
| [004 - Image Recognition](Classes/Lesson004-ImageRecognition) | Achar elementos na tela por imagem | `locateOnScreen()`, `center()`, `confidence`, tratamento de erro |
| [005 - Job Scraper](Classes/Lesson005-JobScraper) | Web scraping + automação de e-mail | Selenium, CSV, PyAutoGUI, Pyperclip |

## Tecnologias

- Python 3
- Selenium + webdriver-manager
- PyAutoGUI (com OpenCV para comparar imagens)
- Pyperclip
- CSV (biblioteca padrão)

## Como rodar

Requisitos: Python 3, Google Chrome e uma sessão de desktop (o PyAutoGUI controla o mouse e o teclado de verdade). Os scripts foram feitos no Windows; as coordenadas de tela das aulas 002 e 003 são da minha tela e precisam ser ajustadas na sua.

```bash
git clone https://github.com/gabriel-oliveira5/Python-Automation-Lab.git
cd Python-Automation-Lab

pip install selenium webdriver-manager pyautogui opencv-python pyperclip
```

Rode o job scraper de dentro da pasta dele, para ele achar as imagens de referência:

```bash
cd Classes/Lesson005-JobScraper
python main.py
```

> Esteja logado no Gmail no navegador padrão antes de rodar. Troque o e-mail de destino no `main.py` pelo seu. Não mexa no mouse nem no teclado enquanto o script envia o e-mail.

## Estrutura do projeto

```
Python-Automation-Lab/
├── Classes/
│   ├── Lesson001-MouseCoordinates/
│   ├── Lesson002-MouseClicks/
│   ├── Lesson003-KeyboardAutomation/
│   ├── Lesson004-ImageRecognition/
│   │   └── images/              # imagens de referência do locateOnScreen
│   └── Lesson005-JobScraper/
│       ├── main.py              # scraper + automação do e-mail
│       ├── vagas.csv            # exemplo de saída
│       └── images/              # botões do Gmail usados no reconhecimento de imagem
└── README.md
```

## Próximos passos

- Coletar mais dados de cada vaga (empresa, local, salário, link)
- Enviar o e-mail pela API do Gmail ou por SMTP, em vez de controlar a tela
- Esperar os elementos da página com `WebDriverWait` em vez de `time.sleep()` fixo
- Adicionar um `requirements.txt`

## Autor

**Gabriel Oliveira** · [GitHub](https://github.com/gabriel-oliveira5)
