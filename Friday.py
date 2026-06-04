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

print('************************************************************************************************')
print('************************************************************************************************')

# Monthly Revenue: 4 months x 3 products

revenue = np.array([
    [320, 150, 480],   # January
    [290, 200, 510],   # February
    [350, 180, 460],   # March
    [400, 220, 530],   # April
])

# shape: (4 rows=months, 3 cols=products)


# axis=0: collapse rows → one value PER COLUMN (per product)
print('Total revenue per product:  ',revenue.sum(axis=0))
print('Average per product:  ',revenue.mean(axis=0).round(1))
print('Best month per product:  ',revenue.max(axis=0))

# axis=1: collapse columns → one value PER ROW (per month)
print('Total revenue per month:   ', revenue.sum(axis=1))
print('Average per month:         ', revenue.mean(axis=1).round(1))
print('Best product each month:   ', revenue.argmax(axis=1))

# No axis: collapse everything to a single scalar
print('Grand total:               ', revenue.sum())
print('Overall average:           ', revenue.mean().round(1))

print('************************************************************************************************')
print('************************************************************************************************')
print('************************************************************************************************')
print('************************************************************************************************')

rng = np.random.default_rng(42)
grades = np.column_stack([
        rng.normal(65, 12, 200).clip(0, 100),
        rng.normal(70, 10, 200).clip(0, 100),
        rng.normal(60, 15, 200).clip(0, 100),
    ])

# shape: (200 students, 3 subjects: math, english, science)
# shape: (200 students, 3 subjects: math, english, science)
subjects = ['Math', 'English', 'Science']

#Finding the Average score per subject

for i, subj in enumerate(subjects):
    print(f'{subj} avg: {grades[:,i].mean():.1f}')

# Q2: Each student's average across subjects
student_avg = grades.mean(axis=1)   # shape: (200,)
print(f'\nHighest student avg: {student_avg.max():.1f}')
print(f'Lowest student avg:  {student_avg.min():.1f}')
# Q3: How many students passed all three subjects (>=50)?
passed_all = np.all(grades >= 50, axis=1)   # True if all 3 >= 50
print(f'Passed all subjects: {passed_all.sum()} / {len(grades)}')
# Q4: Top 10 students by average
top10_idx = student_avg.argsort()[-10:][::-1]
print(f'Top 10 student averages: {student_avg[top10_idx].round(1)}')