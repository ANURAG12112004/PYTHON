from scipy import stats

# Example dataset
data = [10, 20, 30, 40, 50, 50]

# 1. Calculating Mode using scipy.stats.mode()
mode_result = stats.mode(data)

# Output the mode and count
print("Mode:", mode_result.mode)  # mode_result.mode contains the most frequent value
