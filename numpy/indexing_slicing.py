#Index:   0   1   2   3
#Array:  10  20  30  40

import numpy as np
arr = np.array([10, 20, 30, 40])
print(arr[0]) #10
print(arr[2]) #30
print(arr[3]) #40


#Negative Indexing (from end)
import numpy as np
arr = np.array([10, 20, 30, 40])
print(arr[-3]) #20


# Slicing in 1D Array
# Slicing = take a range
#array[start : end] #end is NOT included
import numpy as np
arr = np.array([10, 20, 30, 40])
print(arr[1:3]) #20 30


import numpy as np
arr = np.array([10, 20, 30, 40])
print(arr[:3]) #10 20 30 # [:3] this means count from start
print(arr[3:]) #40 
print(arr[2:]) #30 40


#2D Array
arr2 = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
#if Access single element
print(arr2[0, 1])
print(arr2[1, 2])
print(arr2[2, 1])
print(arr2[2]) #access entire row [70, 80, 90]
print(arr2[1]) #access entire row [40, 50, 60]
print(arr2[:, 1]) #access a full column [20, 50, 80]
print(arr2[:, 2]) #access a full column [30, 60, 90]

#the data showing in tablular form 
# 0    1   2 #this is the indexing
#0# 10   20  30
#1# 40   50  60
#2# 70   80  90

arr2 = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
print(arr2[0:2, 1:3])
# [[20 30] #0, 1 row & 2, 3 are column
#  [50 60]]

