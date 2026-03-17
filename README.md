# 🏥 Medical Note Classifier
> AI-powered clinical note analysis using Natural Language Processing

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![Transformers](https://img.shields.io/badge/Transformers-HuggingFace-orange.svg)
![spaCy](https://img.shields.io/badge/NLP-spaCy-blue.svg)

## 📌 Overview
This project presents an intelligent Medical Note Classifier that automatically analyzes clinical notes using state-of-the-art NLP techniques. The system extracts key medical entities such as symptoms, medications, and conditions, and classifies the note into a medical category with a confidence score.

## ✨ Features

| 🔬 Condition Classification | Classifies notes into 9 medical categories using zero-shot learning |
| 💊 Medication Detection | Identifies drug names from clinical text |
| 🤒 Symptom Extraction | Detects 18+ common medical symptoms |
| ⚠️ Severity Assessment | Rates severity as High / Medium / Low |
| 👤 Patient Info Extraction | Extracts age, gender and patient details |
| 📋 Sample Notes | 3 built-in clinical note samples to test |

## 🛠️ Tech Stack
- **Backend:** Python, Flask
- **NLP Models:** facebook/bart-large-mnli (Zero-shot Classification)
- **NER:** spaCy (en_core_web_sm)
- **Frontend:** HTML, CSS, JavaScript

## 📁 Project Structure
```
medical-note-classifier/
├── templates/
│   └── index.html        # Frontend UI
├── classifier.py         # NLP classification logic
├── app.py               # Flask web server
├── requirements.txt     # Dependencies
└── README.md
```

## ▶️ How to Run

### Prerequisites
- Python 3.9+
- pip

### Installation
```bash
# Clone the repository
git clone https://github.com/Sreenithi-25/Medical-Note-Classifier.git
cd Medical-Note-Classifier

# Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm

# Run the application
python app.py
```

### Access
Open your browser and go to:
```
http://127.0.0.1:5000
```

## 🧠 How It Works
1. User pastes a clinical note into the web interface
2. spaCy extracts named entities — symptoms, medications, patient info
3. BART zero-shot classifier identifies the medical condition category
4. Severity is assessed based on keyword analysis
5. Results are displayed with confidence scores

## 📊 Supported Medical Categories
- Cardiovascular Disease
- Respiratory Illness
- Diabetes
- Neurological Disorder
- Infection
- Mental Health Condition
- Gastrointestinal Disorder
- Musculoskeletal Disorder
