import numpy as np

def analyze_data(data):
    # Calculate the number of observations
    num_observations = np.size(data)

    # Calculate the average
    avg = np.mean(data)

    # Find the minimum and maximum values
    min_value = np.min(data)
    max_value = np.max(data)

    # Calculate the standard deviation
    std_dev = np.std(data)

    # Return the results
    return {
        "num_observations": num_observations,
        "average": avg,
        "min_value": min_value,
        "max_value": max_value,
        "std_dev": std_dev
    }
