## ques-1
import numpy as np
arr = np.array([10, 20, 30, 40, 50], dtype=np.int8)
print(arr)
print(arr.dtype)


## ques-2
import numpy as np
arr= np.array([100, 200, 300, 400], dtype=np.int32)
print(arr)
print(arr.dtype)


## ques-3
import numpy as np
arr=np.array([10, 20, 30, 40, 50], dtype=np.int64)
print(arr)
print(arr.dtype)


## ques-4
import numpy as np
arr = np.array([10, 50, 100, 150, 255], dtype=np.uint8)
print(arr)
print(arr.dtype)


## ques-5
import numpy as np
arr1 = np.array([1.5, 2.5, 3.5], dtype=np.float32)
arr2=np.array([1.5, 2.5, 3.5], dtype=np.float64)
print(arr1)
print(arr1.dtype)
print(arr2)
print(arr2.dtype)


## ques-6
import numpy as np
arr = np.array([True, False, True, True, False], dtype=np.bool_)
print(arr)
print(arr.dtype)


## ques-7
import numpy as np
arr = np.array([2+3j, 4+5j, 6+7j], dtype=np.complex64)
print(arr)
print(arr.dtype)


## ques-8
import numpy as np
arr = np.array(["Python", "NumPy", "Pandas"], dtype=np.str_)
print(arr)
print(arr.dtype)


## ques-9
import numpy as np
arr = np.array([10, "Python", 3.14, True], dtype=object)
print(arr)
print(arr.dtype)


## ques-10
import numpy as np
# Integer numbers
arr1 = np.array([10, 20, 30], dtype=np.int32)
print(arr1, arr1.dtype)

# Large integer numbers
arr2 =np.array([100, 200, 300], dtype=np.int64)
print(arr2, arr2.dtype)

# Unsigned integer numbers (0 to 255)
arr3=np.array([10, 50, 100], dtype=np.uint8)
print(arr3, arr3.dtype)

# Decimal numbers
arr4= np.array([1.5, 2.5, 3.5], dtype=np.float32)
print(arr4, arr4.dtype)

# Decimal numbers with higher precision
arr5 = np.array([1.5, 2.5, 3.5], dtype=np.float64)
print(arr5, arr5.dtype)

# True and False values
arr6 = np.array([True, False, True], dtype=np.bool_)
print(arr6, arr6.dtype)

# Complex numbers
arr7 = np.array([2+3j, 4+5j, 6+7j], dtype=np.complex64)
print(arr7, arr7.dtype)

# Strring values
arr8 = np.array(["Python", "NumPy"], dtype=np.str_)
print(arr8, arr8.dtype)

# Different types of valyes
arr9 = np.array([10, "Python", 3.14], dtype=object)
print(arr9, arr9.dtype)
