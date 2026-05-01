import numpy as np
arr = np.array([10, 20, 30, 40])
print(arr)
print(type(arr))


a = np.array([1, 2, 3])
print(a)

b = np.array([[1, 2, 3],
              [4, 5, 6]])
print(b)
print(a.shape)   # 1D
print(b.shape)   # 2D
#(3,) -> 3 is a elements
#(2, 3) -> 2 rows, 3 column

#Indexing (Access Elements)
print(a[0])
print(a[2])

#for 2D
print(b[0, 1])   # row 0, column 1


#Slicing (Very Important for Data)
print(a[1:3])     # from index 1 to 2
print(b[:, 1])    # all rows, column 1


x = np.array([5, 10, 15, 20, 25])
print(x.shape) #(5,) bcoz this is 1D array and , comma indicates to tuple and 5 output means it has 5 element
print(x[1]) #10
print(x[1:4]) #[10, 15, 20]