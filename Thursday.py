import numpy as np

rng = np.random.default_rng(seed=42)

#uniform floats in [0.0, 1.0]

u = rng.random(8)
print ('Uniform:  ', u.round(3))

# Integers- low inclusive ,high exclusive

dice = rng.integers(low=1, high=7, size=10)
print('Dice rolls:  ', dice)

# Now trying the normal Gaussian distribution
# loc=mean, scale=standard deviation

heights = rng.normal(loc=170, scale=10, size=8)
print('Heights:  ',heights.round(1))

#Now trying Uniform  distribution over a range

temps = rng.uniform(low=18.0, high=35.0, size=6)
print('Temps:  ', temps.round(1))

# Trying to verify seed reproductibility

rng2 = np.random.default_rng(seed=42)
u2 = rng2.random(8)
print('same ?',np.all(u == u2))

print('************************************************************************************************')
print('************************************************************************************************')

# Shuffling and Choosing

rng3 = np.random.default_rng(seed=7)

data = np.arange(10)
print (data)

# Shuffling in place (modifies the array)
rng3.shuffle(data)
print('Shuffled:  ',data)

# Random Samping WITHOUT replacment like drawing cards

population =np.array(['Alice', 'Bob', 'Carol', 'Dave', 'Eve', 'Frank'])
sample = rng3.choice(population, size=3, replace=False)
print('Sample:  ',sample)

# Random Sampling WITH replacment, like rolling dice repeatedly
with_rep = rng3.choice(population, size=5, replace=True)
print('With replacment: ',with_rep)

# Weighted choice -some outcomes are more likely

colours = ['red', 'blue', 'green']
weights = [0.6, 0.3, 0.1]
picks = rng3.choice(colours, size=10, p=weights)
print('Weighted picks:  ',picks)


print('************************************************************************************************')
print('************************************************************************************************')

# SIMULATION
#This is wher NumPy really shines.Instead of complex maths, 
#we just run an experiment thousands of times and count the results

rng4 = np.random.default_rng(seed=0)

#simulation: 1 coin flips
n = 100_000
flips = rng4.integers(0, 2, size=n)  #0=Tails ,1=heads
print(f'Heads: {flips.mean()*100: .2f}% (expect ~50%)')


#  Simulation 2: Sum of two dice 
rolls = 50_000
d1 = rng4.integers(1, 7, size=rolls)
d2 = rng4.integers(1, 7, size=rolls)
totals = d1 + d2
print(f'Sevens: {np.sum(totals==7)/rolls*100:.2f}%  (expect ~16.67%)')
print(f'Most common sum: {np.bincount(totals).argmax()}')
#  Simulation 3: Generate a realistic student dataset 
n_students = 200
math   = rng4.normal(loc=65, scale=12, size=n_students).clip(0, 100)
english= rng4.normal(loc=70, scale=10, size=n_students).clip(0, 100)
sci    = rng4.normal(loc=60, scale=15, size=n_students).clip(0, 100)
# Stack into a (200, 3) dataset: each row is one student
grades = np.column_stack([math, english, sci])
print('Dataset shape:', grades.shape)   # (200, 3)
print('Math mean:', grades[:, 0].mean().round(1))
print('Top scorer overall:', grades.sum(axis=1).max().round(1))