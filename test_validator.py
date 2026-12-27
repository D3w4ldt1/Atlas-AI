# =========================
# TESTING
# =========================

from core.data_validator import validate_data
import numpy as np

test_datasets = {
    "Normal data": np.array([10, 20, 30]),
    "Empty data": np.array([]),
    "Text data": np.array(["hello", "world"]),
    "Missing data": np.array([10, np.nan, 30])
}

for name, dataset in test_datasets.items():
    print(f"\nTesting: {name}")
    results = validate_data(dataset)
    print(results)