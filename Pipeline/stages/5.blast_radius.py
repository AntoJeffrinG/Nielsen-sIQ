import json
import joblib
import numpy as np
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
    "blastRadius"
)



# =====================================================
# Feature Order
# =====================================================

FEATURES = [

    "total_auth_attempts",

    "failed_attempts",

    "failure_rate",

    "unique_failed_users",

    "lockout_count",

    "failure_velocity",

    "unique_applications",

    "critical_applications",

    "affected_idp_providers",

    "growth_rate"

]



# =====================================================
# Load Models
# =====================================================

classifier = joblib.load(

    os.path.join(
        MODEL_DIR,
        "blast_radius_classifier.pkl"
    )

)


encoder = joblib.load(

    os.path.join(
        MODEL_DIR,
        "blast_radius_encoder.pkl"
    )

)


users_regressor = joblib.load(

    os.path.join(
        MODEL_DIR,
        "blast_radius_users_regressor.pkl"
    )

)


apps_regressor = joblib.load(

    os.path.join(
        MODEL_DIR,
        "blast_radius_apps_regressor.pkl"
    )

)



# =====================================================
# Convert JSON to Vector
# =====================================================

def json_to_vector(data):

    features = data["features"]

    vector = [

        features[name]

        for name in FEATURES

    ]

    return np.array(
        [vector]
    )



# =====================================================
# Blast Radius Prediction
# =====================================================

def predict_blast_radius(
        incident_data
):


    X = json_to_vector(
        incident_data
    )



    # Classification

    class_prediction = classifier.predict(
        X
    )[0]


    class_probabilities = classifier.predict_proba(
        X
    )[0]


    confidence = float(
        np.max(class_probabilities)
    )


    blast_radius = encoder.inverse_transform(

        [
            class_prediction

        ]

    )[0]



    # Regression

    estimated_users = users_regressor.predict(
        X
    )[0]


    estimated_apps = apps_regressor.predict(
        X
    )[0]



    estimated_users = int(
        max(
            0,
            estimated_users
        )
    )


    estimated_apps = int(
        max(
            0,
            estimated_apps
        )
    )



    return {

        "blast_radius": blast_radius,

        "confidence": round(
            confidence,
            4
        ),

        "estimated_users_affected":
            estimated_users,

        "estimated_applications_affected":
            estimated_apps

    }



# =====================================================
# Main Execution
# =====================================================

if __name__ == "__main__":


    # Load aggregated blast radius features



    incident =     incident = {


        "incident_id":
            "INC-001",


        "features": {


            "total_auth_attempts": 65000,


            "failed_attempts": 52000,


            "failure_rate": 0.80,


            "unique_failed_users": 42000,


            "lockout_count": 25000,


            "failure_velocity": 850,


            "unique_applications": 35,


            "critical_applications": 10,


            "affected_idp_providers": 3,


            "growth_rate": 0.88

        }

    }



    result = predict_blast_radius(
        incident
    )



    # Print only output

    print(
        json.dumps(
            result,
            indent=4
        )
    )



    # Save pipeline output

    with open(

        os.path.join(
            DATA_DIR,
            "blast_radius_prediction.json"
        ),

        "w"

    ) as f:

        json.dump(
            result,
            f,
            indent=4
        )