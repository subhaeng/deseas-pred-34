import pickle, numpy as np, os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, 'models', 'diabetes_model.pkl'),'rb') as f:
    m = pickle.load(f)
# Create zero-features (12 features)
x = np.zeros((1,12))
print('Pred:', m.predict(x)[0], 'Proba:', m.predict_proba(x).max())
