import pandas as pd

def load_and_clean(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)

    df = df.dropna()

    df["edad"] = df["edad"].astype(int)
    df["ingresos"] = df["ingresos"].astype(float)
    df["compra"] = df["compra"].astype(int)

    return df


# entrenar clasificador
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

def train_model(df: pd.DataFrame):
    X = df[["edad", "ingresos"]]
    y = df["compra"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)

    score = model.score(X_test, y_test)
    print(f"Accuracy: {score:.2f}")

    return model

#Guardar modelo 
import joblib

def save_model(model, path = "model.joblib"):
    joblib.dump(model, path)

def load_model(path = "model.joblib"):
    return joblib.load(path)


def main():
    df = load_and_clean("datos.csv")
    model = train_model(df)
    save_model(model)

if __name__ == "__main__":
    main() 