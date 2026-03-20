import cv2
import numpy as np
from sklearn.ensemble import RandomForestClassifier

# Train model (dummy training)
X = np.random.rand(100, 5)
y = np.random.randint(2, size=100)

model = RandomForestClassifier()
model.fit(X, y)

def extract_features(image_path):
    img = cv2.imread(image_path)
    img = cv2.resize(img, (128, 128))

    mean = np.mean(img)
    std = np.std(img)

    edges = cv2.Canny(img, 100, 200)
    edge_density = np.mean(edges)

    sharpness = cv2.Laplacian(img, cv2.CV_64F).var()
    color_var = np.var(img)

    return [mean, std, edge_density, sharpness, color_var]


def explain(features):
    mean, std, edge, sharpness, color = features
    reasons = []

    if edge < 20:
        reasons.append("Low edge detail (common in AI images)")

    if sharpness < 50:
        reasons.append("Low sharpness detected")

    if std < 40:
        reasons.append("Less texture variation")

    if color < 500:
        reasons.append("Unusual color distribution")

    if not reasons:
        reasons.append("Natural patterns detected")

    return reasons


def predict_image(image_path):
    features = extract_features(image_path)

    prediction = model.predict([features])[0]
    confidence = max(model.predict_proba([features])[0])

    reasons = explain(features)

    if prediction == 1:
        return "AI Generated", round(confidence * 100, 2), reasons
    else:
        return "Real Image", round(confidence * 100, 2), reasons