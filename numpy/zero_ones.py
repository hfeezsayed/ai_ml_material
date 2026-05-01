#ZEROS
import numpy as np
print(np.zeros((2, 3)))
# [[0. 0. 0.]
#  [0. 0. 0.]]
print(np.ones((2, 3)))
# [[1. 1. 1.]
#  [1. 1. 1.]]

np.random.rand(5)
#array([0.31341804, 0.7911684 , 0.99032254, 0.25318629, 0.98714582])

np.random.rand(2, 3)
# array([[0.50461203, 0.83250476, 0.89200763],
#        [0.83944153, 0.82317795, 0.44420507]])


np.random.randint(1, 100, size=(3, 3)) #start from 1, range will go till 100 and will be 3 rows and 3 column


arr = np.array([10, 20, 30, 40])
np.sum(arr) #100
np.mean(arr) #25.0
np.max(arr) #40
np.min(arr) #10

#column wise sum
#axis 0 means column
#axis 1 means row
arr2 = np.array([[1,2,3],[4,5,6]])
np.sum(arr2, axis=0)
#array([5, 7, 9])


#where() – AI FILTERING TOOL 🔥
marks = np.array([30, 60, 80, 45])
np.where(marks >= 50, "pass", "fail")
#array(['fail', 'pass', 'pass', 'fail'], dtype='<U4')

