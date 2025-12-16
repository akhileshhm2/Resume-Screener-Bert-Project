from transformers import pipeline
import re

# Load BERT NER model once
ner = pipeline("ner", model="dslim/bert-base-NER", aggregation_strategy="simple")

# Job titles to filter
JOB_TITLES = [
    "intern", "data scientist", "software engineer", "developer",
    "analyst", "student", "trainee", "machine learning engineer",
]

def is_job_title(text):
    return any(job in text.lower() for job in JOB_TITLES)

def extract_candidate_name(text, filename=None):
    lines = text.split("\n")
    first_25 = "\n".join(lines[:25])

    # Run NER on top lines
    results = ner(first_25)

    # Collect PERSON entities, filter out job titles
    person_entities = [r["word"].strip() for r in results if r["entity_group"] == "PER"]
    person_entities = [p for p in person_entities if not is_job_title(p)]

    if person_entities:
        return person_entities[0]

    # Regex fallback: 2–3 word names
    for line in lines[:15]:
        clean = line.strip()
        if re.match(r"^[A-Za-z]{2,}\s+[A-Za-z]{2,}(\s+[A-Za-z]{2,})?$", clean):
            if not is_job_title(clean):
                return clean

    # Filename fallback
    if filename:
        name = filename.split("/")[-1].split("\\")[-1]
        name = re.sub(r"\.pdf|\.docx|_|-|resume|cv", " ", name, flags=re.I).strip()
        if name:
            return name

    return "Unknown"
