import numpy as np
#1 to 10(1D)
x=np.arange(1,11,1)
print(x)

#2 to 5(1D)
x=np.arange(2,6)
print(x)

#0 to 8(1D)
x=np.arange(9)
print(x)

#print the value from 0 to 8 in 3X3 matrix
x=np.arange(9).reshape(3,3)
print(x)


#1D all zero
x=np.zeros(5)
print(x)

#2D all zero
x=np.zeros((4,4))
print(x)

#2D all zero
x=np.ones((4,4))
print(x)


#start 4 end 70 -9 values equal gap
x=np.linspace(4,70,9)
print(x)


x=[25,43,65,67,81,73,72,69,73,83,91]
#slice strt 2 end 9 step 2
r=x[2:10:2]
print(r)