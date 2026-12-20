# 🌿 Smart Career Guide

A Flask web app that tests a student's technical knowledge with a 20-question quiz and gives personalized career guidance based on the result.

## Features
- Student login with name, roll number and branch selection
- Branch-wise quiz (CSE, Specialised CSE, ECE, Mechanical, Civil, Chemical, Biomedical, Robotics, Agriculture)
- 20 multiple-choice questions loaded from CSV datasets
- Score, skill level (Beginner / Intermediate / Advanced) and percentage
- Strong and weak topic analysis (DBMS, ML, DSA, OOP, Web, Cyber)
- Personalized guidance:
  - Areas to improve
  - Skills to focus on
  - Recommended courses
  - Mini project ideas
  - Job roles
  - Estimated salary range
- Retry option to take the quiz again

## Tech Stack
- **Backend:** Python, Flask
- **Frontend:** HTML, CSS
- **Data:** CSV datasets (one per branch)

## Project Structure
```
Smart_Career_guide/
├── app.py
├── requirements.txt
├── Procfile
├── datasets/        # question banks (CSV)
├── static/          # CSS and images
└── templates/       # HTML pages (index, quiz, result, recommendation)
```

## How to Run Locally
1. Clone the repository
   ```bash
   git clone https://github.com/Gopikaspurthi13/smart-career-guide.git
   cd smart-career-guide
   ```
2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```
3. Start the app
   ```bash
   python app.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.

## Screenshots
Add your screenshots here (login page, quiz page, result page, guidance page).

## Author
**Gopika** — [GitHub](https://github.com/Gopikaspurthi13)
