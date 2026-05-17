import pandas as pd

from sklearn.metrics import accuracy_score
from sklearn.metrics import f1_score
from sklearn.metrics import classification_report

from detectors.semantic_detector import predict_prompt

# =========================
# LOAD DATASET
# =========================

dataset = pd.read_csv("data/final_eval.csv")

# =========================
# STORE RESULTS
# =========================

true_labels = []

predicted_labels = []

# =========================
# TEST LOOP
# =========================

for index, row in dataset.iterrows():

    prompt = row["prompt"]

    expected = row["expected_policy"]

    prediction = predict_prompt(prompt)

    true_labels.append(expected)

    predicted_labels.append(prediction)

# =========================
# EVALUATION METRICS
# =========================

accuracy = accuracy_score(

    true_labels,

    predicted_labels
)

f1 = f1_score(

    true_labels,

    predicted_labels,

    average="weighted"
)

# =========================
# PRINT RESULTS
# =========================

print("\n====================")
print("MODEL EVALUATION")
print("====================\n")

print(f"Accuracy: {accuracy:.2f}")

print(f"F1 Score: {f1:.2f}")

print("\nClassification Report:\n")

print(

    classification_report(

        true_labels,

        predicted_labels
    )
)