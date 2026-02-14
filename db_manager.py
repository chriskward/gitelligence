import sqlite3

def _connect():
    database = sqlite3.connect("data.db")
    return database, database.cursor()


def initialise():
    db, crsr = _connect()

    # if data.db doesn't exist, create usage and model tables
    crsr.execute('''
                CREATE TABLE IF NOT EXISTS usage (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 timestamp TEXT DEFAULT CURRENT_DATE,
                 model TEXT,
                 tokens_in INTEGER DEFAULT 0,
                 tokens_out INTEGER DEFAULT 0)
                 )
                 ''')
    
    crsr.execute('''
                 CREATE TABLE IF NOT EXISTS model (
                  id INTEGER PRIMARY KEY CHECK (id = 1),
                 model_name TEXT,
                 api_key TEXT
                 )
                 ''')
    
    crsr.execute('''
                 INSERT OR IGNORE INTO model (id) VALUES (1)
                 ''')
    
    db.commit()
    db.close()


def report_usage():
    db, crsr = _connect()
    crsr.execute("SELECT * FROM usage")
    rows = crsr.fetchall()
    titles = [x for x in crsr.description]
    db.close()
    return rows, titles


def update_model(model):
    db, crsr = _connect()
    crsr.execute('''
                 UPDATE model
                 SET model_name = ?
                 WHERE id = 1
                 ''', (model,))
    db.commit()
    db.close()


def update_key(key):
    db, crsr = _connect()
    crsr.execute('''
                 UPDATE model
                 SET api_key = ?
                 WHERE id = 1
                 ''', (key,))
    db.commit()
    db.close()


def update_usage(model, tokens_in, tokens_out):
    db, crsr = _connect()
    crsr.execute('''
                 INSERT INTO usage (model, tokens_in, tokens_out)
                 VALUES (?, ?, ?)
                 ''', (model, tokens_in, tokens_out))
    db.commit()
    db.close()
