import json
import os
import sqlite3
from contextlib import closing
from pathlib import Path


SCHEMA_PATH = Path(__file__).with_name("schema.sql")


def init_db(database_path):
    """Create the database directory and initialize its schema."""
    os.makedirs(os.path.dirname(database_path), exist_ok=True)
    with closing(sqlite3.connect(database_path)) as connection, connection:
        with SCHEMA_PATH.open("r", encoding="utf-8") as schema_file:
            connection.executescript(schema_file.read())


def save_analysis(
    database_path,
    filename,
    target_role,
    resume_score,
    ats_score,
    missing_skills,
    suggestions,
):
    """Persist one resume analysis, serializing list-valued fields as JSON."""
    with closing(sqlite3.connect(database_path)) as connection, connection:
        connection.execute(
            """
            INSERT INTO resume_analyses (
                filename,
                target_role,
                resume_score,
                ats_score,
                missing_skills,
                suggestions
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                filename,
                target_role,
                resume_score,
                ats_score,
                json.dumps(missing_skills),
                json.dumps(suggestions),
            ),
        )