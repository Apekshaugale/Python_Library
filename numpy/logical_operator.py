import numpy as np
# logical_and()
# if we want to perform element-wise AND operation on two arrays then we can use logical_and() function
a=np.array([True,False,True,False])
b=np.array([True,True,False,False])

c=np.logical_and(a,b)
print(c)


a=np.array([1,2,3,4])
b=np.array([0.0,3,4,5])

c=np.logical_and(a,b)
print(c)


# logical_or()
# if we want to perform element-wise OR operation on two arrays then we can use logical_or() function

a=np.array([True,False,True,False])
b=np.array([True,True,False,False])

c=np.logical_or(a,b)
print(c)

a=np.array([0,2,3,4])
b=np.array([0.0,3,4,5])

c=np.logical_or(a,b)

print(c)


# logical_not()
# if we want to perform element-wise NOT operation on an array then we can use logical_not() function

a=np.array([True,False,True,False])
b=np.logical_not(a)
print(b)

b=np.array([0,2,3,4])
c=np.logical_not(b)
print(c)


# logical_xor()
# if we want to perform element-wise XOR operation on two arrays then we can use logical_xor() function
# if both output are different the output will be True otherwise False

a=np.array([True,False,True,False])
b=np.array([True,True,False,False])

c=np.logical_xor(a,b)

print(c)