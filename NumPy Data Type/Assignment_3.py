## ques-1
import numpy as np
arr = np.array([True, False, True, False, True], dtype=np.bool_)
print(arr)
print(arr.dtype)


## ques-2
import numpy as np
arr= np.array([True, False, True, True, False], dtype=np.bool_)
print(arr)
print(arr.dtype)


## ques-3
import numpy as np
arr=np.array([2+3j, 4+5j, 6+7j], dtype=np.complex64)
print(arr)
print(arr.dtype)


## ques-4
import numpy as np
arr = np.array([2+3j, 4+6j, 8+10j], dtype=np.complex64)
print(arr)
print(arr.dtype)


## ques-5
import numpy as np
arr = np.array(["Python", "Java", "HTML", "CSS", "SQL"], dtype=np.str_)
print(arr)
print(arr.dtype)


## ques-6
import numpy as np
arr = np.array(["Python", "NumPy", "Pandas"], dtype=np.str_)
print(arr)
print(arr.dtype)


## ques-7
import numpy as np
arr = np.array([10, "Python", 3.14, True], dtype=object)
print(arr)
print(arr.dtype)


## ques-8
import numpy as np
arr = np.array([100, "NumPy", False], dtype=object)
print(arr)
print(arr.dtype)


## ques-9
import numpy as np
arr1 =np.array([True, False, True], dtype=np.bool_)
arr2=np.array([2+3j, 4+5j, 6+7j], dtype=np.complex64)
print(arr1)
print(arr1.dtype)
print(arr2)
print(arr2.dtype)


## ques-10
import numpy as np
# Boolean data
arr1 =np.array([True, False, True], dtype=np.bool_)
print(arr1, arr1.dtype)
# Complex data
arr2 = np.array([2+3j, 4+5j, 6+7j], dtype=np.complex64)
print(arr2, arr2.dtype)
# String data
arr3= np.array(["Python", "NumPy", "Pandas"], dtype=np.str_)
print(arr3, arr3.dtype)
# Object data
arr4 = np.array([10, "Python", 3.14, True], dtype=object)
print(arr4, arr4.dtype)
