
# ==========================================
# ATLAS - Main Entry Point
# ==========================================

# Import configuration settings
import config

# Import ATLAS components
from ingestion.data_loader import load_data
from core.data_validator import validate_data
from core.data_analyzer import analyze_data


# Main function: controls the entire system
def main():

    # Display startup banner
    print("=" * 40)
    print(f"  {config.PROJECT_NAME} AI SYSTEM")
    print(f"  Version: {config.VERSION}")
    print("=" * 40)

    # --------------------------------------
    # STEP 1: LOAD DATA
    # --------------------------------------

    print("\n[1] Loading dataset...")

    data = load_data("data/sensor_readings.csv")

    print("Dataset loaded successfully.")

    # --------------------------------------
    # STEP 2: VALIDATE DATA
    # --------------------------------------

    print("\n[2] Validating dataset...")

    validation = validate_data(data)

    print(validation)

    # Stop if the dataset is invalid
    if not validation["is_valid"]:
        print("\nERROR: Dataset failed validation.")
        return

    print("Dataset passed validation.")

    # --------------------------------------
    # STEP 3: ANALYZE DATA
    # --------------------------------------

    print("\n[3] Analyzing dataset...")

    results = analyze_data(data)

    # Display analysis results
    print("\nAnalysis Results:")

    for name, value in results.items():
        print(f"{name}: {value}")

    # --------------------------------------
    # SYSTEM COMPLETE
    # --------------------------------------

    print("\nATLAS analysis complete.")


# Run main() when this file is executed directly
if __name__ == "__main__":
    main()
