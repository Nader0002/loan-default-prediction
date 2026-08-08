-- Create a table to store prediction requests and results.

CREATE TABLE IF NOT EXISTS predictions (
    id SERIAL PRIMARY KEY,

    age INTEGER,
    income NUMERIC,
    loan_amount NUMERIC,
    credit_score INTEGER,
    months_employed INTEGER,
    num_credit_lines INTEGER,
    interest_rate NUMERIC,
    loan_term INTEGER,
    dti_ratio NUMERIC,

    education TEXT,
    employment_type TEXT,
    marital_status TEXT,
    has_mortgage TEXT,
    has_dependents TEXT,
    loan_purpose TEXT,
    has_cosigner TEXT,

    prediction TEXT,
    default_probability NUMERIC,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);