
# 🌍 AI Language Translation Tool

An interactive language translation application built using Python, Streamlit and the MyMemory Translation API.

## Features

- Translate text between multiple languages.
- Select source and target languages.
- Swap languages instantly.
- Clear input functionality.
- Character counter.
- Translation result display.
- API error handling and timeout management.
- Automated unit testing.

## Technologies Used

- Python 3.12
- Streamlit
- Requests
- MyMemory Translation API
- Unittest

## Project Structure

```text
CodeAlpha_LanguageTranslationTool/
├── translator/
│   ├── __init__.py
│   └── translate.py
├── tests/
│   └── test_translate.py
├── screenshots/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project:

```bash
cd CodeAlpha_LanguageTranslationTool
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Translation API

MyMemory Translation API:

https://mymemory.translated.net/

## Internship

CodeAlpha Artificial Intelligence Internship

## Author

Developed as part of the CodeAlpha AI Internship.
