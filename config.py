"""Configuration settings for the Resume Shortlisting System."""

import os
from pathlib import Path
from typing import Dict, List

# Base paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESUMES_DIR = DATA_DIR / "resumes"
JOB_DESCRIPTIONS_DIR = DATA_DIR / "job_descriptions"
EXTRACTED_DATA_DIR = DATA_DIR / "extracted"
PREDEFINED_DATA_DIR = DATA_DIR / "predefined"

# Create directories if they don't exist
for directory in [RESUMES_DIR, JOB_DESCRIPTIONS_DIR, EXTRACTED_DATA_DIR, PREDEFINED_DATA_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Supported file formats
SUPPORTED_RESUME_FORMATS = [".pdf", ".docx", ".doc", ".txt"]
SUPPORTED_JD_FORMATS = [".pdf", ".docx", ".doc", ".txt"]

# Model configurations
MODELS_TO_USE = [
    "tfidf",
    "neural",
    "ensemble"
]

# Scoring thresholds
SCORE_THRESHOLDS = {
    "shortlist": 0.80,      # >= 80%: Shortlist
    "manual_review": 0.40,  # 40-80%: Manual review
    "reject": 0.00          # < 40%: Reject
}

# Text cleaning settings
TEXT_CLEANING_CONFIG = {
    "remove_urls": True,
    "remove_emails": False,
    "remove_special_chars": True,
    "convert_to_lowercase": True,
    "remove_extra_whitespace": True,
    "remove_stopwords": False
}

# Skills extraction settings
SKILLS_EXTRACTION_CONFIG = {
    "min_skill_length": 2,
    "max_skills_per_resume": 100,
    "skill_confidence_threshold": 0.5
}

# Experience extraction settings
EXPERIENCE_EXTRACTION_CONFIG = {
    "min_experience_length": 5,
    "date_formats": ["%B %Y", "%b %Y", "%Y", "%m/%Y"],
    "experience_keywords": [
        "experience", "worked", "worked on", "responsible for",
        "managed", "developed", "implemented", "designed",
        "led", "contributed", "involved", "participated"
    ]
}

# Matching algorithm settings
MATCHING_CONFIG = {
    "weight_skills": 0.40,
    "weight_experience": 0.35,
    "weight_projects": 0.15,
    "weight_keywords": 0.10,
    "min_match_threshold": 0.30
}

# Model weights in ensemble
ENSEMBLE_WEIGHTS = {
    "tfidf": 0.35,
    "neural": 0.50,
    "keyword": 0.15
}

# Predefined skills database
PREDEFINED_SKILLS_DB = PREDEFINED_DATA_DIR / "skills_database.json"
PREDEFINED_KEYWORDS_DB = PREDEFINED_DATA_DIR / "keywords_database.json"

# Output file paths
EXTRACTED_RESUMES_TEXT = EXTRACTED_DATA_DIR / "resumes_text.json"
EXTRACTED_JD_TEXT = EXTRACTED_DATA_DIR / "job_descriptions_text.json"
EXTRACTED_SKILLS = EXTRACTED_DATA_DIR / "skills_data.json"
EXTRACTED_EXPERIENCE = EXTRACTED_DATA_DIR / "experience_data.json"
MATCHES_RESULTS = EXTRACTED_DATA_DIR / "matches_results.json"

# Logging configuration
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "log_file": BASE_DIR / "logs" / "shortlisting.log"
}

# NLP configurations
SPACY_MODEL = "en_core_web_sm"
NLTK_RESOURCES = ["punkt", "stopwords", "wordnet"]
