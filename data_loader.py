
# ==========================================
# ATLAS - Data Loader
# ==========================================

import pandas as pd

def load_data(file_path):
    # Read the CSV file
    dataset = pd.read_csv(file_path)

    # Convert the data to a NumPy array
    data = dataset.to_numpy()

    # Return the data
    return data