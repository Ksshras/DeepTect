import os
import joblib
import numpy as np

from sklearn.ensemble import RandomForestClassifier

from utils.feature_extractor import extract_features

X = []
y = []

real_folder = "dataset/real"
fake_folder = "dataset/fake"

for file in os.listdir(real_folder):

    path = os.path.join(real_folder, file)

    try:
        features = extract_features(path)

        X.append(features)

        y.append(0)

    except:
        pass

for file in os.listdir(fake_folder):

    path = os.path.join(fake_folder, file)

    try:
        features = extract_features(path)

        X.append(features)

        y.append(1)

    except:
        pass

X = np.array(X)
y = np.array(y)

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X, y)

joblib.dump(
    model,
    "models/deeptect_model.pkl"
)

print("Model trained successfully")