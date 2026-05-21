import numpy as np

data = np.array([23,45, 12, 67, 34, 89, 11, 56, 78, 40])

print('sum:  ',data.sum())
print('mean:  ',data.mean())
print('median:  ',np.median(data))
print('std:  ',data.std().round(2))
print('var:  ',data.var().round(2))
print('min:  ',data.min())
print('max:   ',data.max())


# argmin / argmax return the INDEX of the min/max value
print('min at index:', data.argmin())  # position 6 (value 11)
print('max at index:', data.argmax())  # position 5 (value 89)

# percentiles — useful for outlier detection
print('25th percentile:', np.percentile(data, 25))
print('75th percentile:', np.percentile(data, 75))
print('IQR:', np.percentile(data, 75) - np.percentile(data, 25))