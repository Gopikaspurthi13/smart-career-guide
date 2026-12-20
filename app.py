from flask import Flask, render_template, request
import csv, random

app = Flask(__name__)

streams = [
    "Specialised CSE","CSE","ECE","Mechanical",
    "Civil","Robotics","Biomedical",
    "Agriculture","Chemical Engineering"
]

files = {
    "Specialised CSE": "datasets/specialised_cse.csv",
    "CSE": "datasets/cse.csv",
    "ECE": "datasets/ece.csv",
    "Mechanical": "datasets/mechanical.csv",
    "Civil": "datasets/civil.csv",
    "Robotics": "datasets/robotics.csv",
    "Biomedical": "datasets/biomedical.csv",
    "Agriculture": "datasets/agriculture.csv",
    "Chemical Engineering": "datasets/chemical.csv"
}

def load_questions(file):
    questions = []
    with open(file, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            options = [
                row["option1"],
                row["option2"],
                row["option3"],
                row["option4"]
            ]
            random.shuffle(options)

            questions.append({
                "q": row["question"],
                "options": options,
                "answer": row["answer"],
                "topic": row["topic"]
            })
    return questions

@app.route("/")
def home():
    return render_template("index.html", streams=streams)

@app.route("/quiz", methods=["POST"])
def quiz():
    stream = request.form["stream"]

    questions = load_questions(files[stream])
    random.shuffle(questions)
    questions = questions[:20]

    return render_template("quiz.html", questions=questions)

@app.route("/result", methods=["POST"])
def result():
    results = []
    score = 0
    topic_score = {}

    for i in range(1, 21):
        q = request.form.get(f"q{i}_question")
        user = request.form.get(f"q{i}")
        correct = request.form.get(f"q{i}_correct")
        topic = request.form.get(f"q{i}_topic")

        if topic not in topic_score:
            topic_score[topic] = {"correct":0,"total":0}

        topic_score[topic]["total"] += 1

        if user == correct:
            score += 1
            topic_score[topic]["correct"] += 1

        results.append({
            "question": q,
            "user": user,
            "correct": correct
        })

    strong, weak, focus = [], [], []

    for t in topic_score:
        acc = topic_score[t]["correct"] / topic_score[t]["total"]

        if acc >= 0.7:
            strong.append(t)
        elif acc >= 0.4:
            focus.append(t)
        else:
            weak.append(t)

    percentage = (score/20)*100

    if percentage >= 75:
        level = "Advanced"
    elif percentage >= 40:
        level = "Intermediate"
    else:
        level = "Beginner"

    return render_template(
        "result.html",
        results=results,
        score=score,
        strong=", ".join(strong) or "None",
        weak=", ".join(weak) or "None",
        focus=", ".join(focus) or "None",
        level=level,
        percentage=round(percentage,2)
    )

@app.route("/recommendation", methods=["POST"])
def recommendation():
    weak = request.form.get("weak")
    stream = request.form.get("stream")

    skills = []
    courses = []
    projects = []
    jobs = []
    salary = ""

    # 🔹 STREAM BASED LOGIC
    if stream == "Specialised CSE" or stream == "CSE":
        jobs = ["Software Developer", "Data Analyst", "ML Engineer"]
        salary = "₹4 LPA – ₹15 LPA"
    elif stream == "Robotics":
        jobs = ["Robotics Engineer", "Automation Engineer", "AI Engineer"]
        salary = "₹5 LPA – ₹18 LPA"
    elif stream == "Agriculture":
        jobs = ["Agricultural Officer", "Agri Consultant", "Farm Manager"]
        salary = "₹3 LPA – ₹10 LPA"
    elif stream == "Biomedical":
        jobs = ["Biomedical Engineer", "Clinical Engineer", "Lab Specialist"]
        salary = "₹4 LPA – ₹12 LPA"
    elif stream == "Chemical Engineering":
        jobs = ["Process Engineer", "Plant Engineer", "Quality Analyst"]
        salary = "₹5 LPA – ₹16 LPA"
    else:
        jobs = ["Engineer", "Analyst"]
        salary = "₹3 LPA – ₹10 LPA"

    # 🔹 WEAK AREA BASED LOGIC
    if "ML" in weak or "AI" in weak:
        skills.append("Machine Learning")
        courses.append("ML Algorithms & Model Building")
        projects.append("Prediction System Project")

    if "DBMS" in weak or "Data" in weak:
        skills.append("Database Management")
        courses.append("SQL & Data Handling")
        projects.append("Database Management System")

    if "Web" in weak:
        skills.append("Full Stack Development")
        courses.append("Frontend + Backend Development")
        projects.append("Portfolio Website")

    if "Cyber" in weak:
        skills.append("Cyber Security")
        courses.append("Network Security Basics")
        projects.append("Security Analysis Tool")

    if len(skills) == 0:
        skills = ["Problem Solving", "Core Concepts"]
        courses = ["Advanced Practice"]
        projects = ["Real-world Project"]

    return render_template(
        "recommendation.html",
        weak=weak,
        skills=skills,
        courses=courses,
        projects=projects,
        jobs=jobs,
        salary=salary
    )

if __name__ == "__main__":
    app.run(debug=True)