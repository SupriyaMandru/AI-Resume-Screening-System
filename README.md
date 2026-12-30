# AI-Based Resume Screening and Job Category Prediction System

An AI-powered resume screening system that uses Natural Language Processing (NLP) and Machine Learning to analyze resumes, predict suitable job categories, identify skills, calculate a resume score, and provide career-oriented recommendations.

## 📌 Project Overview

Recruiters often need to review a large number of resumes for different job roles. Manually screening resumes can be time-consuming and may make it difficult to consistently identify relevant skills and job categories.

This project provides a simple web-based AI Resume Screening System where a user can upload a resume in PDF format. The system extracts the resume text, cleans and preprocesses it, converts the text into numerical features using TF-IDF, and uses a trained Machine Learning model to predict the most suitable job category.

The system also performs basic skill extraction and skill-gap analysis and provides a career recommendation based on the predicted category.

## 🎯 Objectives

- Automate basic resume screening.
- Extract and preprocess text from PDF resumes.
- Predict a suitable job category using Machine Learning.
- Identify skills mentioned in the resume.
- Identify suggested skills based on the predicted job category.
- Calculate a basic resume score based on required skills.
- Provide career-oriented recommendations.
- Provide a simple web interface using Flask.

## 🚀 Key Features

### 1. Resume Upload
Users can upload their resume in PDF format through the web application.

### 2. Resume Text Extraction
The system uses `pdfplumber` to extract text from the uploaded PDF.

### 3. Text Cleaning
The extracted resume text is cleaned by:
- Removing URLs
- Removing special characters
- Converting text to lowercase
- Removing extra spaces

### 4. TF-IDF Feature Extraction
The cleaned resume text is converted into numerical features using TF-IDF (Term Frequency–Inverse Document Frequency).

### 5. Job Category Prediction
A trained Machine Learning classification model predicts the most suitable job category.

### 6. Prediction Confidence
The application displays the model's prediction confidence.

### 7. Skill Detection
The system checks the cleaned resume text for predefined technical and professional skills.

### 8. Skill Gap Analysis
The system compares detected skills with predefined required skills for selected job categories and suggests skills that can be learned.

### 9. Resume Score
A basic resume score is calculated based on the percentage of required skills detected for the predicted category.

### 10. Career Recommendation
The application provides a career-oriented recommendation based on the predicted job category.

## 🧠 Technologies Used

### Programming Language
- Python

### Machine Learning & NLP
- Machine Learning
- Natural Language Processing (NLP)
- TF-IDF
- Scikit-learn
- Text Classification

### Web Development
- Flask
- HTML
- CSS

### Libraries
- Pandas
- NumPy
- pdfplumber
- NLTK
- Joblib
- Pickle

### Development Tools
- Jupyter Notebook
- VS Code
- Git
- GitHub

## 🔄 Project Workflow

```text
Resume PDF
    ↓
Resume Upload
    ↓
PDF Text Extraction
    ↓
Text Cleaning & Preprocessing
    ↓
TF-IDF Feature Extraction
    ↓
Machine Learning Model
    ↓
Job Category Prediction
    ↓
Skill Detection
    ↓
Skill Gap Analysis
    ↓
Resume Score
    ↓
Career Recommendation
    ↓
Result Display
```

## 📁 Project Structure

```text
AI-Resume-Screening-System/
│
├── app/
│   ├── app.py
│   └── templates/
│       ├── index.html
│       └── result.html
│
├── dataset/
│   └── Resume.csv/
│       └── Resume.csv
│
├── models/
│   ├── model.pkl
│   └── tfidf.pkl
│
├── notebooks/
│   ├── data_exploration.ipynb
│   └── text_cleaning.ipynb
│
├── .gitignore
├── README.md
└── requirements.txt
```

## ⚙️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/SupriyaMandru/AI-Resume-Screening-System.git
```

### 2. Open the project

```bash
cd AI-Resume-Screening-System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment on Windows

```bash
venv\Scripts\activate
```

### 5. Install the required libraries

```bash
pip install -r requirements.txt
```

### 6. Run the Flask application

```bash
cd app
python app.py
```

### 7. Open the application

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## 📊 Machine Learning Components

The project uses:

- Resume text as the input.
- Text preprocessing for cleaning.
- TF-IDF for converting text into numerical features.
- A trained classification model for job category prediction.
- Prediction probabilities to calculate confidence.

The trained model and TF-IDF vectorizer are stored in the `models` directory.

## 📝 Output

After uploading a resume, the application displays:

- Predicted Job Role
- Prediction Confidence
- Resume Score
- Detected Skills
- Suggested Skills to Learn
- Career Recommendation

## 🔮 Future Enhancements

Possible future improvements include:

- Improving model accuracy with more training data.
- Supporting additional job categories.
- Adding advanced Named Entity Recognition (NER) for better skill extraction.
- Using more advanced NLP models.
- Adding resume ranking for multiple candidates.
- Adding recruiter/admin dashboards.
- Improving skill matching using semantic similarity.
- Deploying the application as a cloud-based service.

## 👩‍💻 Author

**Supriya Mandru**

B.Tech – Artificial Intelligence & Data Science

GitHub: [SupriyaMandru](https://github.com/SupriyaMandru)