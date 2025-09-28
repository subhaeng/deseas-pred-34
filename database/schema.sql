-- PostgreSQL schema for patients table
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
