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


