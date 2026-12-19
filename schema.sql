CREATE TABLE IF NOT EXISTS resume_analyses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT NOT NULL,
    target_role TEXT NOT NULL,
    resume_score INTEGER NOT NULL,
    ats_score INTEGER NOT NULL,
    missing_skills TEXT NOT NULL,
    suggestions TEXT NOT NULL
);