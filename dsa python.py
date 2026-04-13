a=[1,2,3,4,5,7]
print(type(a))
import numpy as np
a=np.array(a)
print(type(a))
print(a.ndim)
print(a)

b=[[1,2,3],[5,6,7]]
b=np.array(b)
print(type(b))
print(b.ndim)
print(b)

b=[[[1,2,3],[5,6,7]],[[3,6,7],[1,2,5]]]
b=np.array(b)
print(type(b))
print(b.ndim)
print(b)
