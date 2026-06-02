# Resume Shortlisting Model

An automated resume screening system that uses multiple machine learning models to match candidate resumes with job descriptions and determine shortlisting status.

## Features

- **Multi-Model Support**: Uses different ML models for robust candidate evaluation
- **Resume Processing**: Extracts text from PDF and DOCX files
- **Text Extraction**: Separates and stores resume and job description text in JSON format
- **Text Cleaning**: Normalizes and cleans extracted text data
- **Skills Extraction**: Identifies and categorizes candidate skills
- **Experience Extraction**: Extracts work experience and project details
- **Project Relevance**: Matches project experience with job requirements
- **Scoring System**: Generates comprehensive matching scores
- **Decision Making**: Outputs shortlist/reject/manual review decisions

## Project Structure

```
├── main.py                          # Main orchestration script
├── config.py                        # Configuration settings
├── requirements.txt                 # Python dependencies
├── models/
│   ├── __init__.py
│   ├── base_model.py               # Base model class
│   ├── tfidf_model.py              # TF-IDF based model
│   ├── neural_model.py             # Neural network model
│   └── ensemble_model.py           # Ensemble model combining multiple models
├── processors/
│   ├── __init__.py
│   ├── document_processor.py       # Document reading and parsing
│   ├── text_extractor.py           # Text extraction logic
│   ├── text_cleaner.py             # Text cleaning and normalization
│   ├── skill_extractor.py          # Skill extraction from text
│   ├── experience_extractor.py     # Experience and project extraction
│   └── matcher.py                  # Resume to JD matching logic
├── data/
│   ├── resumes/                    # Input resume files
│   ├── job_descriptions/           # Input job description files
│   ├── extracted/
│   │   ├── resumes_text.json       # Extracted resume texts
│   │   ├── job_descriptions_text.json  # Extracted JD texts
│   │   ├── skills_data.json        # Extracted skills
│   │   ├── experience_data.json    # Extracted experiences
│   │   └── matches_results.json    # Final matching results
│   └── predefined/
│       ├── skills_database.json    # Predefined skills database
│       └── keywords_database.json  # Predefined keywords database
├── utils/
│   ├── __init__.py
│   ├── logger.py                   # Logging utility
│   ├── validators.py               # Data validation functions
│   └── constants.py                # Application constants
└── tests/
    ├── __init__.py
    ├── test_processors.py          # Unit tests for processors
    └── test_models.py              # Unit tests for models
```

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Place resume files in `data/resumes/`
2. Place job description files in `data/job_descriptions/`
3. Run the main script:
   ```bash
   python main.py
   ```

## Output

The system generates:
- `resumes_text.json`: Extracted text from all resumes
- `job_descriptions_text.json`: Extracted job description texts
- `skills_data.json`: Extracted skills from resumes
- `experience_data.json`: Extracted experiences and projects
- `matches_results.json`: Final shortlisting decisions and scores

## Decision Output

For each resume-JD pair, the system outputs:
- **SHORTLIST**: Candidate matches >80% threshold
- **REJECT**: Candidate matches <40% threshold
- **MANUAL_REVIEW**: Candidate matches 40-80% threshold
