from fastapi import FastAPI, HTTPException
import joblib
import numpy as np

MODEL_PATH = "model.joblib"


def load_model(model_path):
	try:
		model = joblib.load(model_path)
		return model
	except Exception as e:
		print(f"Error loading model: {e}")
		raise RuntimeError("Failed to load the model.") from e


app = FastAPI()
model = load_model(MODEL_PATH)


@app.post("/predict")
def predict(features: dict):
	try:
		features_array = np.array([list(features.values())])
		prediction = model.predict(features_array)
		return {"prediction": int(prediction[0])}
	except Exception as e:
		raise HTTPException(status_code=400, detail=f"Error during prediction: {e}")
