#!/usr/bin/env python
# coding: utf-8

# In[1]:


#numpy
import numpy as np


# In[2]:


x=np.arange(12)       #generates a numbers from 0 to 11
print(x)


# In[3]:


#array copying
var=x.copy()
print(var)


# In[4]:


var[0:6]=55


# In[5]:


print(var)


# In[6]:


#astype()
# it will allows you to converting from one to another datatype


# In[8]:


x=np.arange(12)
print(x)
print(type(x))
print(x.dtype)


# In[11]:


print("initial datatype",x.dtype)
y=x.astype("float")
print("updated datatype",y.dtype)
print(y)


# In[13]:


x=8
y=float(x)
print(y)
print(type(y))


# In[14]:


x=np.arange(12)
print(x)


# In[15]:


y=np.arange(16).reshape(4,4)
print(y)


# In[16]:


z=np.arange(36).reshape(3,4,3)
print(z)


# In[18]:   


#iterating 1d array
for q in x:
    print(q)


# In[19]:


#iterating 2d array
for t in y:
    for a in t:
        print(a)


# In[20]:


#iterating 3d array
for j in z:
    for i in j:
        for t in i:
            print(t)


# In[22]:


#iterating 3d array in single for loop by using nditer
for c in np.nditer(z):
    print(c)


# In[23]:


#operators in numpy
x=np.arange(12)
print(x)


# In[24]:


print(x[2]+x[5])


# In[25]:


x.nbytes


# In[26]:


print(z)


# In[28]:


z.size


# In[29]:


z.shape


# In[30]:


x=np.array([3,2,5,1,7,8,3,1,8,9,0])
np.sort(x)


# In[31]:


#concatenating a arrays
x=np.array([1,2,3])
y=np.array([4,5,6])
z=np.concatenate([x,y])
print(z)
\

# In[35]:


x=np.array([[1,2,3],[4,5,6]])
y=np.array([[7,8,9],[10,11,12]])
z=np.concatenate([x,y],axis=1)
print(z)
#by default axis will be 0


# In[ ]:


# axis=1----------concatenating by row wise
# axis=0----------concatenating by column wise

