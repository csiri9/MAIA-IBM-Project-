import joblib
import numpy as np


model = joblib.load("model.pkl")
label_encoder = joblib.load("label_encoder.pkl")




def calculate_health_score(
    temperature,
    plastic_density,
    water_ph,
    dissolved_oxygen,
    coral_health,
    fish_population,
    biodiversity
):
    """
    Returns an ecosystem health score between 0 and 100.
    """

    score = (
        coral_health * 0.30
        + fish_population * 0.20
        + biodiversity * 0.20
        + dissolved_oxygen * 3
        + (8.4 - abs(8.1 - water_ph)) * 5
        - plastic_density * 0.20
        - abs(temperature - 26) * 4
    )

    score = max(0, min(100, score))

    return round(score, 2)




def predict_risk(
    temperature,
    plastic_density,
    water_ph,
    dissolved_oxygen,
    coral_health,
    fish_population,
    biodiversity,
    pollution_level
):

    features = np.array([[
        temperature,
        plastic_density,
        water_ph,
        dissolved_oxygen,
        coral_health,
        fish_population,
        biodiversity,
        pollution_level
    ]])

    # Predict Risk Level
    prediction = model.predict(features)

    risk_level = label_encoder.inverse_transform(prediction)[0]

    # Calculate Health Score
    health_score = calculate_health_score(
        temperature,
        plastic_density,
        water_ph,
        dissolved_oxygen,
        coral_health,
        fish_population,
        biodiversity
    )

    # Calculate Prediction Confidence (Risk Percentage)
    if hasattr(model, "predict_proba"):

        probabilities = model.predict_proba(features)[0]

        risk_percentage = round(max(probabilities) * 100, 2)

    else:

        risk_percentage = None

    return risk_level, health_score, risk_percentage