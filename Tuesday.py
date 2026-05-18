import numpy as np

a = np.array([5, 10, 15, 20, 25, 30, 35, 40,])

#single element indexed counts from end

print('The first Element: ',a[0])
print('The last Element:  ',a[-1])
print('The second last Element:  ',a[-2])

#slicing: [start:stop:step]-Stop EXCLUSIVE

print('The Indices 2,3,4:  ',a[2:5])
print('From beggening to index 3(exclusive):  ',a[:3])
print('From index 5 to end:  ',a[5:])
print('Every other element in two step:  ',a[::2])
print('Reversed:   ',a[:: -1])

#fancy indexing by giving a list of positions

print (a[[0, 3, 7]])

print('************************************************************************************************')

print('2D indexing ')

m = np.array([[10, 20, 30, 40],
             [50, 60, 70, 80],
             [90, 100, 110, 120]])

#single Element
print ('Row 0, Column 0:  ',m[0, 0])
print ('Row 1, column 2:   ',m[1, 2])
print ('Last row , last column:  ',m[-1,-1])

#Full row or Column
print('Entire first row:   ',m[0, :])
print('Entire Second column:  ',m[:, 1])


#Sub-Matrix slicing
print('Bottom  Right:  ',m[1:, 2:])
print('Top-left:   ',m[:2, :2])

#Challenge to self: extract [20, 30] from row 0 and [60, 70] from row 1
print('************************************************************************************************')
print(m[0:2, 1:3])

print('************************************************************************************************')
print('************************************************************************************************')



# Boolean Masking- Filtering by condition

scores = np.array([45, 72, 88, 55, 91, 63, 78, 39, 95, 61])

# step 1 creating the mask - a boolean array
mask = scores >= 70
print ('Mask:  ',mask)

#step 2 applying the mask to filter

high = scores[mask]
print('High scores:   ',high)


# Now lets try and combine conditions -use & (and), or ,not

middle = scores[(scores >= 60) & (scores < 80)]
print ('60-79 range:  ',middle)

# Trying to count how many passed
print('Count passed:  ', np.sum(scores >=60))
print ('pass rate:  ', np.mean((scores >=60)*100), 'percent')

# IN-PLACE modification — replace all fails with 50
scores_copy = scores.copy()
scores_copy[scores_copy < 50] = 50
print('After floor:', scores_copy)