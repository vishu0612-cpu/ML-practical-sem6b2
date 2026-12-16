
import numpy as np

# 2D Array
b = np.array([[10, 20, 30, 50, 10],
              [1, 2, 3, 5, 6]])

print(b)
print("Dim:", b.ndim)


# 3D Array
b = np.array([[10, 20, 30, 50, 10],
              [1, 2, 3, 5, 6],
              [1, 1, 1, 1, 1]])

print(b)
print("Dim:", b.ndim)
print("Shape:", b.shape)
print("Size:", b.size)
print("Item Size:", b.itemsize)
print("Data type:", b.dtype)


# Arange Function
d = np.arange(0, 100, 2)
print(d)

# Reshape Function
e = np.reshape(d, (10, 5))

f = np.reshape(e, (2, 5, 5))

print(f)

# Array Slicing
print("Last element:", d[10])
print("Element upto 10:", d[:10])

print("Last 5 element:", d[-5:])

print("Alternative Numbers:", d[::2])
