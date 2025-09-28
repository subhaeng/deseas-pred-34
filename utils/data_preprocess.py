import numpy as np

def parse_features(form, expected=12):
    # returns numpy array of shape (1, expected)
    vals = []
    for i in range(1, expected+1):
        v = form.get(f'f{i}', type=float, default=0.0)
        vals.append(v)
    return np.array(vals).reshape(1, -1)
