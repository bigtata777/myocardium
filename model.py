import joblib
import os
import pandas as pd
from pathlib import Path

PATH_MODEL = "/home/albertaker/repasos_python24/MVC/modelo_infarto_artifact.pkl"

PATH = Path(PATH_MODEL)

if not PATH.exists():
    raise FileNotFoundError("archivo no encontrado")

_artifact = joblib.load(PATH)
_model = _artifact["model"]
_features = _artifact["features"]

def predict_heart_attack(patient_data : dict):
    
    """
    Recibe los datos de un paciente y devuelve:
    - predicción (0 = no infarto, 1 = infarto)
    - probabilidad de infarto
    """
    
    # comvertir data del paciente a un data frame
    
    df = pd.DataFrame([patient_data])
    
    df = df[_features]
    
    predict_proba = _model.predict_proba(df)[0][1]
    
    dict_proba = {
        "Probability": float(predict_proba)
    }
    
    return dict_proba


    
    