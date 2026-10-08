import os
import re
import pickle
import pdfplumber
from flask import Flask, render_template, request

# -------------------------
# Skill List
# -------------------------

skills = [
    "Python",
    "Java",
    "C",
    "C++",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Node.js",
    "Flask",
    "Django",
    "Machine Learning",
    "Deep Learning",
    "Data Science",
    "NLP",
    "TensorFlow",
    "Scikit-learn",
    "Git",
    "GitHub",
    "Docker",
    "AWS",
    "MongoDB",
    "MySQL",
    "Linux"
]

# -------------------------
# Required Skills
# -------------------------

required_skills = {

    "ENGINEERING": [
        "Python",
        "SQL",
        "Git",
        "Docker",
        "AWS"
    ],

    "INFORMATION-TECHNOLOGY": [
        "Python",
        "SQL",
        "Git",
        "Docker",
        "AWS"
    ],

    "HR": [
        "Recruitment",
        "Payroll",
        "Communication"
    ],

    "ACCOUNTANT": [
        "Excel",
        "GST",
        "Tally"
    ]

}

# -------------------------
# Career Tips
# -------------------------

career_tips = {

    "ENGINEERING":
    "Learning Docker, AWS, Git and Cloud Computing will improve your chances of becoming a Software Engineer, Backend Developer or Machine Learning Engineer.",

    "INFORMATION-TECHNOLOGY":
    "Strengthen your Cloud Computing, DevOps, Docker and System Design skills to become industry ready.",

    "HR":
    "Improve Communication, Recruitment, Payroll Management and Employee Engagement skills.",

    "ACCOUNTANT":
    "Learn Advanced Excel, GST Filing, Tally Prime and Financial Analysis."

}

# -------------------------
# Resume Cleaning
# -------------------------

def clean_resume(text):

    text = re.sub(r'http\S+', ' ', text)

    text = re.sub(r'[^a-zA-Z ]', ' ', text)

    text = text.lower()

    text = re.sub(r'\s+', ' ', text)

    return text.strip()

# -------------------------
# Flask App
# -------------------------

app = Flask(__name__)

# -------------------------
# Load ML Model
# -------------------------

model = pickle.load(open("../models/model.pkl", "rb"))

tfidf = pickle.load(open("../models/tfidf.pkl", "rb"))

# -------------------------
# Home Page
# -------------------------

@app.route("/")
def home():

    return render_template("index.html")

# -------------------------
# Prediction
# -------------------------

@app.route("/predict", methods=["POST"])
def predict():

    uploaded_file = request.files["resume"]

    file_path = os.path.join("../uploads", uploaded_file.filename)

    uploaded_file.save(file_path)

    extracted_text = ""

    with pdfplumber.open(file_path) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if text:

                extracted_text += text

    cleaned_text = clean_resume(extracted_text)

    print("\n===== CLEANED RESUME TEXT =====")
    print(cleaned_text[:2000])
    print("==============================")

    transformed_text = tfidf.transform([cleaned_text])

    prediction = model.predict(transformed_text)
    probability = model.predict_proba(transformed_text)
    confidence = round(max(probability[0]) * 100, 2)

    predicted_role = prediction[0]

    # -------------------------
    # Skill Extraction
    # -------------------------

    detected_skills = []

    for skill in skills:

        if skill.lower() in cleaned_text:

            detected_skills.append(skill)

    # -------------------------
    # Skill Gap Analysis
    # -------------------------

    missing_skills = []

    if predicted_role in required_skills:

        for skill in required_skills[predicted_role]:

            if skill not in detected_skills:

                missing_skills.append(skill)

    # -------------------------
    # Career Tip
    # -------------------------

    career_tip = career_tips.get(
        predicted_role,
        "Keep improving your technical and communication skills."
    )
    # -------------------------
    # Resume Score
    # -------------------------

    if predicted_role in required_skills:

        total_required = len(required_skills[predicted_role])

        matched = total_required - len(missing_skills)

        resume_score = round((matched / total_required) * 100)

    else:

        resume_score = 0

    print("Prediction:", predicted_role)
    print("Detected Skills:", detected_skills)
    print("Missing Skills:", missing_skills)

    return render_template(

    "result.html",

    prediction=predicted_role,

    confidence=confidence,

    skills=detected_skills,

    missing_skills=missing_skills,

    career_tip=career_tip,

    resume_score=resume_score

)

# -------------------------
# Run Flask
# -------------------------

if __name__ == "__main__":

    app.run(debug=True)