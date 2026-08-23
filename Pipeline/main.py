import subprocess
import os
import json



# =====================================================
# Paths
# =====================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


STAGES_DIR = os.path.join(
    BASE_DIR,
    "stages"
)


DATA_DIR = os.path.join(
    BASE_DIR,
    "data"
)



# =====================================================
# Run Stage
# =====================================================

def run_stage(stage_file, description):

    print("\n")
    print("=" * 70)
    print(f"RUNNING : {description}")
    print("=" * 70)


    stage_path = os.path.join(
        STAGES_DIR,
        stage_file
    )


    result = subprocess.run(

        [
            "python",
            stage_path
        ],

        capture_output=True,

        text=True

    )


    if result.returncode != 0:

        print("\nERROR:")
        print(result.stderr)

        raise Exception(
            f"{description} failed"
        )


    if result.stdout:

        print(
            result.stdout
        )


    print("=" * 70)
    print(f"COMPLETED : {description}")
    print("=" * 70)




# =====================================================
# Print JSON Output
# =====================================================

def print_json(filename):

    path = os.path.join(

        DATA_DIR,

        filename

    )


    if os.path.exists(path):

        print("\nOUTPUT")
        print("-"*50)


        with open(
            path,
            "r"
        ) as f:

            data = json.load(f)



        print(
            json.dumps(
                data,
                indent=4
            )
        )



# =====================================================
# Check Anomaly Result
# =====================================================

def check_anomaly():


    path = os.path.join(

        DATA_DIR,

        "anomaly_result.json"

    )


    with open(
        path,
        "r"
    ) as f:

        result = json.load(f)



    return result["prediction"]




# =====================================================
# Main Pipeline
# =====================================================

def run_pipeline():


    print("\n")
    print("#"*70)
    print(" INCIDENT RECOVERY AI PIPELINE ")
    print("#"*70)



    # =================================================
    # Stage 1 - Anomaly Detection
    # =================================================

    run_stage(

        "3.anomaly_detection.py",

        "ANOMALY DETECTION"

    )


    print_json(

        "anomaly_result.json"

    )



    # =================================================
    # Stop if no anomaly
    # =================================================

    anomaly = check_anomaly()


    if anomaly == "NORMAL":


        print("\n")

        print(
            "No anomaly detected."
        )

        print(
            "Pipeline stopped."
        )

        return




    # =================================================
    # Stage 2 - Root Cause
    # =================================================

    run_stage(

        "4.root_cause.py",

        "ROOT CAUSE CLASSIFICATION"

    )


    print_json(

        "root_cause_result.json"

    )




    # =================================================
    # Stage 3 - Blast Radius
    # =================================================

    run_stage(

        "5.blast_radius.py",

        "BLAST RADIUS PREDICTION"

    )


    print_json(

        "blast_radius_prediction.json"

    )




    # =================================================
    # Stage 4 - RAG Recovery Decision
    # =================================================

    run_stage(

        "6.RAG.py",

        "RAG RECOVERY DECISION ENGINE"

    )



    print("\n")

    print("="*70)

    print(" RAG CHATBOT ACTIVE ")

    print("="*70)

    print()

    print(
        "Interact with the recovery assistant."
    )

    print(
        "Exit the chatbot to continue pipeline."
    )



    input(
        "\nPress ENTER after closing RAG chatbot..."
    )




    # =================================================
    # Stage 5 - User Risk Classification
    # =================================================

    run_stage(

        "7.userRisk.py",

        "USER RISK CLASSIFICATION"

    )


    print_json(

        "user_risk_results.json"

    )




    # =================================================
    # Completed
    # =================================================

    print("\n")

    print("#"*70)

    print(
        " INCIDENT RECOVERY PIPELINE COMPLETED "
    )

    print("#"*70)




# =====================================================
# Entry Point
# =====================================================

if __name__ == "__main__":

    run_pipeline()