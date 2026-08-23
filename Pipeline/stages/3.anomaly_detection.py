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
    "anomaly"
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



# ==========================================
# Load aggregated features
# ==========================================

with open(

    os.path.join(
        DATA_DIR,
        "aggregated_features.json"
    ),

    "r"

) as f:

    aggregated_data = json.load(f)



# ==========================================
# Load model
# ==========================================

model = joblib.load(

    os.path.join(
        MODEL_DIR,
        "anomaly_model.pkl"
    )

)


scaler = joblib.load(

    os.path.join(
        MODEL_DIR,
        "scaler.pkl"
    )

)



# ==========================================
# Prepare features
# ==========================================

X = json_to_vector(
    aggregated_data
)


X_scaled = scaler.transform(
    X
)



# ==========================================
# Prediction
# ==========================================

prediction = model.predict(
    X_scaled
)[0]


score = model.decision_function(
    X_scaled
)[0]



# ==========================================
# Convert output
# ==========================================

if prediction == -1:

    status = "ANOMALY"

else:

    status = "NORMAL"



# Confidence estimation

confidence = min(
    max(
        abs(score) * 5,
        0
    ),
    1
)



# ==========================================
# Final Output
# ==========================================

result = {

    "prediction": status,

    "score": round(
        float(score),
        4
    ),

    "confidence": round(
        float(confidence),
        4
    )

}



# Print only output

print(
    json.dumps(
        result,
        indent=4
    )
)



# ==========================================
# Save pipeline output
# ==========================================

with open(

    os.path.join(
        DATA_DIR,
        "anomaly_result.json"
    ),

    "w"

) as f:

    json.dump(
        result,
        f,
        indent=4
    )