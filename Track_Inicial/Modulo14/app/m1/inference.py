import pandas as pd
from train import load_model

def predict():
    model = load_model("model.joblib")

    nuevo = pd.DataFrame([
        {"edad": 30, "ingresos": 40000}
    ])

    pred = model.predict(nuevo)
    print("Prediccion: ", pred[0])

if __name__ == "__main__":
    predict()