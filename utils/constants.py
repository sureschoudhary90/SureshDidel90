"""Application constants."""

# Decision outcomes
DECISION_SHORTLIST = "SHORTLIST"
DECISION_REJECT = "REJECT"
DECISION_MANUAL_REVIEW = "MANUAL_REVIEW"

# Score levels
SCORE_EXCELLENT = 0.90
SCORE_GOOD = 0.75
SCORE_ACCEPTABLE = 0.60
SCORE_POOR = 0.40

# Common technical skills
TECHNICAL_SKILLS = {
    "programming_languages": [
        "python", "java", "javascript", "c++", "c#", "php", "ruby",
        "go", "rust", "typescript", "kotlin", "swift", "r", "matlab",
        "scala", "perl", "groovy", "haskell", "clojure"
    ],
    "web_frameworks": [
        "django", "flask", "fastapi", "spring", "spring boot",
        "nodejs", "express", "react", "angular", "vue", "nextjs",
        "nuxt", "laravel", "symfony", "rails", "sinatra"
    ],
    "databases": [
        "mysql", "postgresql", "mongodb", "redis", "elasticsearch",
        "cassandra", "dynamodb", "oracle", "sql server", "firestore",
        "sqlite", "mariadb", "neo4j"
    ],
    "cloud_platforms": [
        "aws", "azure", "gcp", "google cloud", "alibaba cloud",
        "digitalocean", "heroku", "ibm cloud"
    ],
    "devops_tools": [
        "docker", "kubernetes", "jenkins", "gitlab ci", "github actions",
        "terraform", "ansible", "puppet", "chef", "vagrant"
    ],
    "data_science": [
        "tensorflow", "keras", "pytorch", "sklearn", "scikit-learn",
        "pandas", "numpy", "matplotlib", "seaborn", "plotly",
        "spark", "hadoop", "machine learning", "deep learning",
        "nlp", "computer vision"
    ],
    "version_control": [
        "git", "github", "gitlab", "bitbucket", "svn"
    ]
}

# Common soft skills
SOFT_SKILLS = [
    "leadership", "communication", "teamwork", "problem solving",
    "critical thinking", "time management", "project management",
    "collaboration", "analytical", "adaptability", "creativity",
    "negotiation", "presentation", "planning", "organization"
]

# Experience-related keywords
EXPERIENCE_KEYWORDS = {
    "years": ["year", "years", "yr", "yrs", "experience"],
    "duration_start": ["from", "since", "starting", "started"],
    "duration_end": ["to", "until", "till", "present", "ongoing"],
    "role_indicators": ["role", "position", "title", "as", "worked as", "worked in"],
    "responsibility": ["responsible", "manage", "led", "lead", "handled", "oversaw"]
}

# Job description keywords
JOB_KEYWORDS = {
    "required": ["required", "must have", "essential", "mandatory"],
    "preferred": ["preferred", "nice to have", "desired", "beneficial"],
    "experience_level": ["junior", "mid-level", "senior", "lead", "principal"],
    "experience_years": [
        "1-2 years", "2-3 years", "3-5 years", "5+ years",
        "5-7 years", "7-10 years", "10+ years"
    ]
}

# Months
MONTHS = {
    "january": 1, "february": 2, "march": 3, "april": 4,
    "may": 5, "june": 6, "july": 7, "august": 8,
    "september": 9, "october": 10, "november": 11, "december": 12,
    "jan": 1, "feb": 2, "mar": 3, "apr": 4,
    "jun": 6, "jul": 7, "aug": 8, "sep": 9,
    "sept": 9, "oct": 10, "nov": 11, "dec": 12
}
