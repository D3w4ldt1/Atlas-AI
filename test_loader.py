
# ==========================================
# ATLAS - Data Loader Test
# ==========================================

from ingestion.data_loader import load_data

# Load the CSV dataset
data = load_data("data/sensor_readings.csv")

# Display the loaded data
print("\nLoaded dataset:")
print(data)

# Display dataset dimensions
print("\nDataset shape:")
print(data.shape)

# Display the data type
print("\nData type:")
print(data.dtype)
