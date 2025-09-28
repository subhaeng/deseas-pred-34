# Disease Prediction Application (Demo)

**Summary**: A demo Flask application that loads two pre-trained classification models (Diabetes & Heart Disease),
accepts numeric feature inputs via a web form, returns a prediction and optional probability, and can save records to a PostgreSQL database.

**What is included**:
- Flask app (`app.py`)
- Demo ML models (`models/diabetes_model.pkl`, `models/heart_model.pkl`) trained on synthetic data
- Utilities for DB interaction (`utils/db_helper.py`)
- Templates and static files for a minimal UI
- `requirements.txt`
- `database/schema.sql` - SQL schema for PostgreSQL
- `README.md` (this file)

**Resume bullet (copy for your CV)**:
- Developed a Disease Prediction Application using Python (Flask), Scikit-learn and PostgreSQL. Implemented logistic regression models, a RESTful prediction endpoint, and secure storage of anonymized patient records using SQLAlchemy. Packaged the project for easy deployment and reproducibility.

## How to run (local)

1. Create & activate a Python virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS / Linux
   venv\Scripts\activate    # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. (Optional) Create a `.env` file to configure database and secret:
   ```env
   DATABASE_URL=postgresql://user:password@localhost:5432/mydb
   FLASK_SECRET=change-me
   ```

4. Initialize DB (if DATABASE_URL provided) and run:
   ```bash
   python app.py
   ```

5. Open http://localhost:5000 in your browser.

## Files of note
- `app.py` - Flask entrypoint and prediction route
- `models/*.pkl` - pickled sklearn Pipelines (scaler + LogisticRegression) — replace with your trained models for production
- `utils/db_helper.py` - SQLAlchemy-based helper for DB init/insert

## Notes / Security
- The included models are trained on synthetic data for demonstration only. Replace with domain-trained models and validate thoroughly before using with real patient data.
- Ensure sensitive data handling & encryption before storing personal data.
