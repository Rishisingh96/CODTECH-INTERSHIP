<h1 align="center">🎓 CODTECH Internship Projects</h1>

<p align="center"><b>Python internship tasks: weather dashboard, PDF report generator and chatbot.</b></p>

<p align="center">
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
</p>

---

## 📌 Overview

Three tasks completed during the CODTECH Python internship.

## 📋 Tasks

| Task | What it does |
|---|---|
| **Task 1: Weather Dashboard** | Fetches weather data from an API (`weather_featch.py`), analyses it with pandas and shows charts in Streamlit (`streamlite_app.py`, `visualize.py`) |
| **Task 2: Automated Report Generator** | Django app that reads CSV/Excel files, analyses the data and generates PDF reports with ReportLab |
| **Task 3: Django Chatbot** | Chatbot with NLTK and scikit-learn, chat history saved in the database |

## ▶️ Run

```bash
# Task 1
cd "Task 1" && pip install -r requirements.txt
cp .env.example .env     # add your weather API key
streamlit run streamlite_app.py

# Task 2 and Task 3
cd "Task 2"   # or "Task 3"
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## 👨‍💻 Author

**Rishi Singh** · Full Stack Developer with AI
[GitHub](https://github.com/Rishisingh96) · [LinkedIn](https://www.linkedin.com/in/rishi-singh-in) · [Portfolio](https://rishi-singh-portfolio.vercel.app)
