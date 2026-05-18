import numpy as np 


# to make a list

a = np.array([10,20,30,40,50])

# doing the inspections

print('values:  ',a)
print ('shape: ',a.shape)
print ('Dtype:  ',a.dtype)
print ('Ndim:  ',a.ndim)
print( 'Itemsize:  ', a.itemsize, 'bytes per element')

#this is now a 2D array

m = np.array([[1, 2, 3],
              [4, 5, 6]])


print ('2D shape:',m.shape)
print ('Size:     ',m.size)



#Evenly spaced Integers(like Python Range)

a = np.arange(0, 20, 2)
print ('arange: ',a)

# Evenly spaced floats
b = np.linspace(0, 1, 6)
print ('linspace : ', b)

#Filled arrays
 
# c = np.zeros((3,4))
# d = np.ones((2,5))
# e = np.full((3,3), 7)
c = np.zeros((3, 4))          # 3x4 grid of 0.0
d = np.ones((2, 5))           # 2x5 grid of 1.0
e = np.full((3, 3), 7)  
#Identifying Matrix
f = np.eye(4)

print('zeros shape:', c.shape)
print('ones shape: ', d.shape)
print('full:\n', e)
print('eye:\n', f)