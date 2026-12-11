import numpy as np

# take()
# if we want to take the value of array at specific index then we can use take() function
a=np.array([10,10,20,30,40,50,60,70,80,90])

y=np.take(a,[0,3])
print(y)

# put()
# if we want to replace the value of array at specific index then we can use put() function
a=np.array([10,10,20,30,40,50,60,70,80,90])
print(a)
np.put(a,[0,3],[100,300])
print(a)


# unique()
# if we want to get the unique value of array then we can use unique() function
a=np.array([10,10,20,30,40,50,60,70,80,90])

b=np.unique(a)
print(b)


# union1d()
# if we want to get the union of two array then we can use union1d() function
a=np.array([10,10,20,30,40,60,70,80,90,50])
b=np.array([1,2,3,4,5])

c=np.union1d(a,b)

print(c)


# intersect1d()
# if we want to get the intersection of two array then we can use intersection1d() function
a=np.array([10,10,20,30,40,60,70,80,90,50])
b=np.array([1,2,3,4,5,10,20,30])

c=np.intersect1d(a,b)

print(c)


# setdiff1d()
# if we want to get the difference of two array then we can use setdiff1d
# it will return the value which is present in first array but not in second array

a=np.array([10,10,20,30,40,60,70,80,90,50])
b=np.array([1,2,3,4,5,10,20,30])

c=np.setdiff1d(a,b)

print(c)


