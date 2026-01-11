# MVC/controller.py

from typing import Dict, Any

from model import predict_heart_attack

# 1) Contrato: variables clínicas obligatorias (inputs del modelo)
REQUIRED_FIELDS = [
    "Age",
    "Gender",
    "Heart rate",
    "Systolic blood pressure",
    "Diastolic blood pressure",
    "Blood sugar",
    "CK-MB",
    "Troponin",
]


# 2) Validación simple: que vengan todos los campos
def validate_patient_data(data: Dict[str, Any]) -> None:
    missing = [k for k in REQUIRED_FIELDS if k not in data]
    if missing:
        raise ValueError(f"Faltan campos obligatorios: {missing}")


# 3) Normalización: convertir a float/int para que el modelo no falle
def normalize_patient_data(data: Dict[str, Any]) -> Dict[str, float]:
    normalized = {}

    # Estos deben ser enteros (o al menos convertibles)
    normalized["Age"] = int(data["Age"])
    normalized["Gender"] = int(data["Gender"])

    # El resto, float (aunque vengan como string desde un form HTML)
    normalized["Heart rate"] = float(data["Heart rate"])
    normalized["Systolic blood pressure"] = float(data["Systolic blood pressure"])
    normalized["Diastolic blood pressure"] = float(data["Diastolic blood pressure"])
    normalized["Blood sugar"] = float(data["Blood sugar"])
    normalized["CK-MB"] = float(data["CK-MB"])
    normalized["Troponin"] = float(data["Troponin"])

    return normalized


# 4) Caso de uso principal: recibe datos del usuario → valida → normaliza → predice
def predict_from_request(payload: Dict[str, Any]) -> Dict[str, Any]:
    """
    Este es el método que llamará app.py.
    - payload: dict crudo que viene del request (JSON o form)
    - return: dict listo para devolver como JSON
    """
    validate_patient_data(payload)
    patient = normalize_patient_data(payload)

    result = predict_heart_attack(patient)  # {"Probability": ...}

    # Respuesta más “API-friendly”
    probability = result["Probability"]
    prediction = 1 if probability >= 0.5 else 0

    return {
        "prediction": prediction,             # 0 o 1
        "probability": probability,           # P(target=1)
        "label": "positive" if prediction == 1 else "negative",
    }
