import os
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.environ.get('DATABASE_URL', '')  # expected like: postgresql://user:pass@host:port/dbname

engine = None
if DATABASE_URL:
    engine = create_engine(DATABASE_URL, echo=False, future=True)

def init_db():
    if not engine:
        return
    create_table_sql = '''
    CREATE TABLE IF NOT EXISTS patients (
        id SERIAL PRIMARY KEY,
        name VARCHAR(200),
        age INTEGER,
        gender VARCHAR(20),
        disease VARCHAR(50),
        features TEXT,
        prediction INTEGER,
        probability FLOAT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    '''
    try:
        with engine.connect() as conn:
            conn.execute(text(create_table_sql))
            conn.commit()
    except SQLAlchemyError as e:
        print('Could not initialize DB:', e)

def insert_patient_record(record: dict):
    if not engine:
        raise RuntimeError('DATABASE_URL not configured. Set the DATABASE_URL environment variable.')
    insert_sql = text('''
        INSERT INTO patients (name, age, gender, disease, features, prediction, probability)
        VALUES (:name, :age, :gender, :disease, :features, :prediction, :probability)
        RETURNING id;
    ''')
    try:
        with engine.connect() as conn:
            res = conn.execute(insert_sql, **record)
            conn.commit()
            new_id = res.scalar_one()
            return int(new_id)
    except SQLAlchemyError as e:
        raise RuntimeError(str(e))
