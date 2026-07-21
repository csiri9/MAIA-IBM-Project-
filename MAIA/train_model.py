import warnings
warnings.filterwarnings("ignore")

import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import GradientBoostingClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)



print("\nLoading dataset...")

df = pd.read_csv("data/marine_dataset.csv")

print(f"Dataset Shape : {df.shape}")



X = df.drop(columns=["Reef_ID", "Risk_Level"])
y = df["Risk_Level"]



label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

joblib.dump(label_encoder, "label_encoder.pkl")

print("Label Encoder Saved.")



X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.20,
    random_state=42,
    stratify=y_encoded
)



models = {
    "Random Forest": RandomForestClassifier(
        n_estimators=300,
        max_depth=12,
        random_state=42
    ),

    "Gradient Boosting": GradientBoostingClassifier(
        random_state=42
    ),

    "Decision Tree": DecisionTreeClassifier(
        random_state=42
    )
}

best_model = None
best_name = ""
best_accuracy = 0



print("\nTraining Models...\n")

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("=" * 60)
    print(name)
    print("=" * 60)

    print(f"Accuracy : {accuracy:.4f}\n")

    print(classification_report(
        y_test,
        predictions,
        target_names=label_encoder.classes_
    ))

    print("Confusion Matrix\n")

    print(confusion_matrix(y_test, predictions))

    print()

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model
        best_name = name




joblib.dump(best_model, "model.pkl")

print("\n" + "=" * 60)
print("TRAINING COMPLETED")
print("=" * 60)

print(f"Best Model      : {best_name}")
print(f"Best Accuracy   : {best_accuracy:.4f}")

print("\nSaved Files")
print("--------------------")
print("✔ model.pkl")
print("✔ label_encoder.pkl")