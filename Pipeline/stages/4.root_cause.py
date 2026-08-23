import json
import joblib
import numpy as np
import os



# ==========================================
# Base Paths
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


DATA_DIR = os.path.join(
    BASE_DIR,
    "data"
)


MODEL_DIR = os.path.join(
    BASE_DIR,
    "models",
    "rootCause"
)



# ==========================================
# Feature order
# ==========================================

FEATURE_NAMES = [

    "total_auth_attempts",
    "failed_attempts",
    "successful_attempts",
    "unique_users",
    "unique_failed_users",
    "lockout_count",
    "failure_rate",
    "failure_velocity",
    "unique_applications",
    "unique_devices",
    "unique_ips",
    "mfa_attempts",
    "mfa_failures",
    "mfa_failure_rate",
    "error_code_concentration",
    "failure_reason_concentration"

]



# ==========================================
# Load models
# ==========================================

model = joblib.load(

    os.path.join(
        MODEL_DIR,
        "incident_classifier.pkl"
    )

)


encoder = joblib.load(

    os.path.join(
        MODEL_DIR,
        "label_encoder.pkl"
    )

)



# ==========================================
# Load input
# ==========================================

with open(

    os.path.join(
        DATA_DIR,
        "aggregated_features.json"
    ),

    "r"

) as file:

    data = json.load(file)



# ==========================================
# Convert JSON to vector
# ==========================================

def json_to_vector(data):

    vector = [

        data[feature]

        for feature in FEATURE_NAMES

    ]

    return np.array(
        [vector]
    )



X = json_to_vector(
    data
)



# ==========================================
# Prediction
# ==========================================

prediction = model.predict(
    X
)


incident = encoder.inverse_transform(
    prediction
)[0]



# ==========================================
# Confidence
# ==========================================

probabilities = model.predict_proba(
    X
)[0]


confidence = max(
    probabilities
)



# ==========================================
# Final Output
# ==========================================

result = {

    "incident_type": incident,

    "confidence": round(
        float(confidence),
        4
    )

}



print(
    json.dumps(
        result,
        indent=4
    )
)



# ==========================================
# Save output
# ==========================================

with open(

    os.path.join(
        DATA_DIR,
        "root_cause_result.json"
    ),

    "w"

) as file:

    json.dump(
        result,
        file,
        indent=4
    )