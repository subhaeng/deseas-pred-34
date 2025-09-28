import os
import pickle
import numpy as np
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv

# Import from utils package (make sure utils/__init__.py exists)
from utils.db_helper import init_db, insert_patient_record

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET", "change-me")

# Load ML models
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "models", "diabetes_model.pkl"), "rb") as f:
    diabetes_model = pickle.load(f)
with open(os.path.join(BASE_DIR, "models", "heart_model.pkl"), "rb") as f:
    heart_model = pickle.load(f)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    form = request.form
    disease = form.get("disease", "diabetes")

    try:
        if disease == "diabetes":
            # Diabetes model expects 8 features
            features = [form.get(f"f{i}", type=float, default=0.0) for i in range(1, 9)]
            model = diabetes_model
        else:
            # Heart model expects 12 features
            features = [form.get(f"f{i}", type=float, default=0.0) for i in range(1, 13)]
            model = heart_model

        features_arr = np.array(features).reshape(1, -1)
    except Exception as e:
        flash("Invalid input: " + str(e))
        return redirect(url_for("index"))

    # Make prediction
    pred = model.predict(features_arr)[0]
    prob = model.predict_proba(features_arr)[0].max() if hasattr(model, "predict_proba") else None

    # Save to DB (optional)
    record_id = None
    if form.get("save_record") == "yes":
        try:
            record = {
                "name": form.get("name", ""),
                "age": int(form.get("age", 0)),
                "gender": form.get("gender", ""),
                "disease": disease,
                "features": ",".join(str(x) for x in features),
                "prediction": int(pred),
                "probability": float(prob) if prob is not None else None,
            }
            record_id = insert_patient_record(record)
        except Exception as e:
            flash("Warning: could not save record to database: " + str(e))

    return render_template(
        "result.html",
        disease=disease,
        prediction=pred,
        probability=prob,
        record_id=record_id,
    )


if __name__ == "__main__":
    # Initialize DB schema if DATABASE_URL is configured
    init_db()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
