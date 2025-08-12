import sqlite3

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            slack_team_id TEXT NOT NULL,
            sectorflow_id TEXT NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS slack_apps (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            slack_bot_token TEXT NOT NULL,
            slack_signing_secret TEXT NOT NULL,
            slack_app_id TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers (id)
        )
    ''')
    conn.commit()
    conn.close()

init_db()
