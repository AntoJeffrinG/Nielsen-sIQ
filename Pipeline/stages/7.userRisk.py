import json
import joblib
import numpy as np
import sys
import os



# =====================================================
# Base Paths
# =====================================================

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
    "userRisk"
)



# =====================================================
# Import User Events
# =====================================================

sys.path.append(
    DATA_DIR
)


from loginevents import events



# =====================================================
# Feature Order
# =====================================================

FEATURES = [

    "total_login_attempts",

    "failed_attempts",

    "failure_rate",

    "mfa_attempts",

    "mfa_failures",

    "known_device",

    "device_trust_score",

    "location_match",

    "impossible_travel",

    "ip_risk_score"

]



# =====================================================
# Load Model
# =====================================================

model = joblib.load(

    os.path.join(
        MODEL_DIR,
        "user_risk_model.pkl"
    )

)


encoder = joblib.load(

    os.path.join(
        MODEL_DIR,
        "risk_label_encoder.pkl"
    )

)



# =====================================================
# JSON → Vector
# =====================================================

def json_to_vector(user_data):

    features = user_data["features"]


    vector = [

        features[name]

        for name in FEATURES

    ]


    return np.array(
        [vector]
    )



# =====================================================
# Predict User Risk
# =====================================================

def predict_user_risk(user_data):


    vector = json_to_vector(
        user_data
    )


    prediction = model.predict(
        vector
    )[0]


    probabilities = model.predict_proba(
        vector
    )[0]


    confidence = float(
        np.max(probabilities)
    )


    risk_class = encoder.inverse_transform(

        [
            prediction
        ]

    )[0]



    return {

        "user_id":
            user_data["user_id"],


        "risk_level":
            risk_class,


        "confidence":
            round(
                confidence,
                4
            )

    }



# =====================================================
# Run Inference
# =====================================================

if __name__ == "__main__":


    results = []


    for user in events:


        result = predict_user_risk(
            user
        )


        results.append(
            result
        )



    output = {

        "total_users_processed":
            len(results),


        "user_risk_results":
            results

    }



    # Print pipeline output

    print(
        json.dumps(
            output,
            indent=4
        )
    )



    # Save pipeline output

    with open(

        os.path.join(
            DATA_DIR,
            "user_risk_results.json"
        ),

        "w"

    ) as f:

        json.dump(
            output,
            f,
            indent=4
        )