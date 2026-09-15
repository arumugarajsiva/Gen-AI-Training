import pandas as pd
import numpy as np
import joblib
import os


def load_model(model_path):
	"""Load the trained heart disease prediction model."""
	if not os.path.exists(model_path):
		raise FileNotFoundError(f"Model file is not found at {model_path}")
	return joblib.load(model_path)
    
def predict_heart_disease(model, feature_names, patient_data):
	if isinstance(patient_data, dict):
		patient_df = pd.DataFrame([patient_data])
	else:
		patient_df = patient_data.copy()

	missing_features = [name for name in feature_names if name not in patient_df.columns]
	if missing_features:
		raise ValueError(
			"Feature names do not match. "
			f"Missing: {missing_features}"
		)
	
	X = patient_df[feature_names]

	predictions = model.predict(X)
	probabilities = model.predict_proba(X)[:, 1]

	results = []
	for i, pred in enumerate(predictions):
		result = {
			"patient_name": patient_df.iloc[i].get('name', 'Unknown'),
			"prediction": int(pred),
			"probability": float(probabilities[i]),
			"risk_level": ('Low Risk' if probabilities[i] < 0.3
							else 'Medium Risk' if probabilities[i] < 0.6
							else 'High Risk')
		}
		results.append(result)

	return results


def display_results(results):
	"""Display heart disease prediction results."""
	for result in results:
		print(
			f"Patient: {result['patient_name']} | "
			f"Prediction: {result['prediction']} | "
			f"Probability: {result['probability']:.2%} | "
			f"Risk Level: {result['risk_level']}"
		)

def main():
	model = load_model("models/heart_disease_model.pkl")
	feature_names = pd.read_csv("models/features.csv")['feature'].tolist()
	df = pd.read_csv("./patients.csv")
	if df is not None:
		results = predict_heart_disease(model, feature_names, df)
		display_results(results)
		results_df = pd.DataFrame(results)
		results_df.to_csv("./results/predictions.csv", index=False)
		
if __name__ == "__main__":
	main()
		







