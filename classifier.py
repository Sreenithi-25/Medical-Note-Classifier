import spacy
from transformers import pipeline
import re

print("Loading NLP models...")
nlp = spacy.load("en_core_web_sm")
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
print("Models loaded!")

SYMPTOM_KEYWORDS = [
    "pain", "fever", "cough", "fatigue", "nausea", "vomiting", "headache",
    "dizziness", "shortness of breath", "chest pain", "weakness", "swelling",
    "rash", "bleeding", "loss of appetite", "insomnia", "anxiety", "depression"
]

CONDITION_LABELS = [
    "cardiovascular disease", "respiratory illness", "diabetes",
    "neurological disorder", "infection", "mental health condition",
    "gastrointestinal disorder", "musculoskeletal disorder", "healthy"
]

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def extract_entities(text):
    doc = nlp(text)
    entities = {"symptoms": [], "conditions": [], "medications": [], "patient_info": []}

    for ent in doc.ents:
        if ent.label_ in ["PERSON", "DATE", "AGE"]:
            entities["patient_info"].append(ent.text)

    text_lower = text.lower()
    for symptom in SYMPTOM_KEYWORDS:
        if symptom in text_lower:
            if symptom not in entities["symptoms"]:
                entities["symptoms"].append(symptom)

    common_meds = ["metformin", "aspirin", "lisinopril", "atorvastatin",
                   "omeprazole", "amoxicillin", "ibuprofen", "paracetamol",
                   "insulin", "warfarin", "prednisone", "levothyroxine"]
    for med in common_meds:
        if med.lower() in text_lower:
            entities["medications"].append(med)

    condition_words = ["diagnosed", "history of", "suffering from",
                      "presents with", "complaint of", "known case of"]
    sentences = text.split('.')
    for sent in sentences:
        for cw in condition_words:
            if cw in sent.lower():
                entities["conditions"].append(sent.strip())
                break

    return entities

def classify_note(text):
    text = clean_text(text)
    if len(text.split()) < 10:
        return {"error": "Note is too short. Please provide more detail."}

    result = classifier(text, CONDITION_LABELS, multi_label=False)
    top_condition = result["labels"][0]
    confidence = round(result["scores"][0] * 100)

    all_scores = [
        {"label": label, "score": round(score * 100)}
        for label, score in zip(result["labels"][:5], result["scores"][:5])
    ]

    entities = extract_entities(text)

    severity_keywords = {
        "high": ["severe", "critical", "emergency", "acute", "sudden", "extreme"],
        "medium": ["moderate", "persistent", "chronic", "recurring", "worsening"],
        "low": ["mild", "minor", "slight", "occasional", "stable"]
    }
    severity = "medium"
    text_lower = text.lower()
    for level, keywords in severity_keywords.items():
        if any(kw in text_lower for kw in keywords):
            severity = level
            break

    return {
        "top_condition": top_condition,
        "confidence": confidence,
        "all_scores": all_scores,
        "entities": entities,
        "severity": severity,
        "word_count": len(text.split())
    }