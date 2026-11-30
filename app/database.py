
import sqlite3

DATABASE = "text_analysis.db"


# Create database table
def init_db():

    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_text TEXT NOT NULL,
            sentiment TEXT NOT NULL,
            keywords TEXT NOT NULL,
            summary TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


# Save analysis results
def save_analysis(text, sentiment, keywords, summary):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.execute("""
        INSERT INTO analysis_history
        (original_text, sentiment, keywords, summary)
        VALUES (?, ?, ?, ?)
    """, (text, sentiment, keywords, summary))

    conn.commit()

    analysis_id = cursor.lastrowid

    conn.close()

    return analysis_id


# Get analysis history
def get_all_analyses():

    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    results = conn.execute("""
        SELECT * FROM analysis_history
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    return [dict(row) for row in results]
