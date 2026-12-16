<div align="center">

# Luis's Project

**This is an interactive web application designed for researchers and anyone interested in exploring and analysing COVID-19 statistics across different countries..**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Demo Video](Video_demo/CW2_Video_Demo.mp4)

<img src="Images/dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

This application simplifies the process of exploring and analysing global COVID-19 statistics by presenting the data through an interactive and user-friendly interface. It is designed for researchers and individuals who want to compare COVID-19 cases, deaths and population figures across different countries and continents. The dataset is retrieved from the disease.sh API with features that allow users to filter, visualise, manage and ask AI-powered questions about the data.

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – filters, metrics and charts built with Streamlit
- **AI chat page** – ask questions about the data using *(name the AI service)*
- **External data** – fetched and loaded automatically from *(API / CSV / web)*

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | *(e.g. OpenAI / Gemini API)* |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/Luis-08-Dr/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
source .\.venv\Scripts\Activate.ps1          # Windows: .venv\Scripts\activate
pip -m pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
AI_API_KEY = "your-key-here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and chart the data.
3. Add, edit or delete records.
4. Open the **Chat AI** page to ask questions about the data.

<img src="Images\Login_page.png" alt="Login page" width="400"> <img src="Images\Chat_AI_Page.png" alt="Chat AI page" width="400">

## Project Structure

```text
CST1510_CW2/
├── main.py              # Streamlit entry point (login / home)
├── pages/
│   ├── 1_Data.py        # Data dashboard and CRUD
│   └── 2_Chat_AI.py     # AI chat assistant
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Table definitions
│   ├── users.py         # User registration and login
│   └── records.py       # CRUD functions for records
├── DATA/                # Raw data and SQLite file
├── fetch_data.py        # Downloads data from the source
├── load_data.py         # Cleans data and loads it into SQLite
├── .streamlit/
│   └── secrets.toml     # API keys (not committed)
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.



## Author


**Luis Fernandes** · Student ID: M01115336 · [GitHub](https://github.com/Luis-08-Dr/CST1510_CW2.git)

Built for **CST1510**, Middlesex University.

Programme: Cyber Security & Digital Forensics.

## Acknowledgements

- **Data:** [disease.sh COVID-19 API](https://disease.sh/v3/covid-19/countries)
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html),  [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **AI Service:** [Groq](https://groq.com/).
- **Learning Resources:** CST1510 lecture materials and laboratory exercises from Weeks 8–12.
- **Generative AI:** "Not used"*
# CST1510_CW2