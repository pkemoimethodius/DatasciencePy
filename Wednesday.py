import numpy as np

a = np.array([1,2,3,4,5])
b = np.array([10,20,30,40,50])


#Lets start with the basic operations -applied element by element

print('add:  ',a + b)
print('subtract: ' ,b - a)
print('multiplication:  ',a*b)
print('division:  ',b/a)
print('power:  ',a**2)
print('modulo:  ',b % 3)


# Using NumPy universal functions (ufuncs) -much faster than math module

print('sqrt:  ', np.sqrt(b))
print('abs:  ',np.abs(np.array([-3, 4, -1, 0])))
print('log:  ',np.log(b))
print('log10:  ',np.log10(b))
print('exp:  ',np.exp(a))

print('************************************************************************************************')
print('************************************************************************************************')


# Scalar Broadcasting
# Using real-world scenario : Applying kenyan VAT (16%) to kenyan products

prices = np.array([100, 450, 200, 1200, 80, 350])

vat_rate = 0.16
prices_with_vat = prices * (1 + vat_rate)
print('Original:   ',prices)
print('With 16% VAT:   ', prices_with_vat.round(2))

# Normalise scores to 0-100 scale
raw = np.array([23, 45, 12, 67, 34, 89, 11, 56])
normalised = (raw / raw.max()) * 100
print('Normalised:', normalised.round(1))

# Subtract the mean (centering — used in ML preprocessing)
centered = raw - raw.mean()
print('Centered mean:', centered.mean().round(10))

print('************************************************************************************************')
print('************************************************************************************************')
print('************************************************************************************************')
print('************************************************************************************************')

# Monthly sales matrix: 3 months x 4 products
sales = np.array([
    [200, 150, 300, 100],   # January
    [180, 200, 280, 130],   # February
    [220, 170, 320, 110],   # March
])
# shape: (3, 4)
# Apply a discount per product (4 values broadcast across all 3 months)
discount = np.array([0.9, 0.85, 0.95, 1.0])  # shape: (4,)
discounted = sales * discount
print('After discount:\n', discounted)
# Add a bonus to every month for product 0 (shape manipulation)
bonus = np.array([[10], [20], [15]])   # shape: (3, 1) — column vector
result = sales + bonus                  # adds 10 to all Jan, 20 to all Feb ...
print('With bonus:\n', result)
# Practical: find % of monthly max for each month
month_max = sales.max(axis=1, keepdims=True)  # shape (3,1)
pct = (sales / month_max * 100).round(1)
print('% of monthly best:\n', pct)