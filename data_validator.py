
# ==========================================
# ATLAS - Data Validator
# ==========================================

import numpy as np


def validate_data(data):

    # Convert input into a NumPy array
    data = np.asarray(data)

    # Check whether the dataset is empty
    is_empty = data.size == 0

    # Check whether the dataset contains numbers
    contains_numbers = data.dtype.kind in 'fi'

    # Check for missing values
    if contains_numbers and not is_empty:
        has_missing_values = np.isnan(data).any()
    else:
        has_missing_values = False

    # Determine whether the dataset is valid
    is_valid = (
        not is_empty
        and contains_numbers
        and not has_missing_values
    )

    # Return validation results
    return {
        "is_empty": is_empty,
        "contains_numbers": contains_numbers,
        "has_missing_values": has_missing_values,
        "is_valid": is_valid
    }
