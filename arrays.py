import numpy as np

arr = np.array([1, 2, 3])

print(np.size(arr))
print(len(arr) != 0) #equal to is_empty() in C
print(arr.item(0)) #equal to at(index) in C
print(np.append(arr, 4))
print(arr)
np.insert(arr, 0, 0)
print(arr)
print(np.pop(arr))
print(arr.remove(3))
print(arr.find(2))