#!/usr/bin/env python
# coding: utf-8

# In[1]:


# libraries in python
# 1.numpy---------numerical analysis----import numpy as np
# 2.pandas--------data manipulation-----import pandas as pd
# 3.matplotlib----data visualization----import matplotlib.pyplot as plt


# In[2]:


# 1.numpy
import numpy as np


# In[6]:


x=np.array([1,2,3,4,5,6])
print(x)
print(type(x))


# In[7]:


#arange
# syntax:arange(start,stop,step)
#number starts from 0


# In[20]:


x=np.arange(16)
print(x)


# In[24]:


#generating a 2d array by using reshape
#reshape
y=np.arange(16).reshape(4,4)
print(y)


# In[12]:


a=np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])
print(a)


# In[14]:


#generating a 3d array
z=np.arange(36).reshape(3,4,3)
print(z)


# In[18]:


q=np.arange(1,20,2)     #each and every time it will steps value as 2
print(q)


# In[21]:


print(x)


# In[23]:


print(x[1:6])


# In[25]:


print(y)


# In[26]:


print(y[2,3])             #2nd row and 3rd col


# In[27]:


print(y[0,2])


# In[28]:


print(y[3,2])


# In[29]:


print(y[0:2,1:3])


# In[30]:


print(y)


# In[31]:


print(y[0:3,0:2])


# In[33]:


print(y[0:2,2:4])


# In[34]:


print(y[2:4,1:3])


# In[35]:


print(z)


# In[37]:


print(z[0,2,2])        #0th matrix,2nd row,3rd col


# In[38]:


print(z[1,0:3,0:2])


# In[39]:


print(z[2,1:3,1:3])


# In[40]:


#astype()


# In[41]:


print(x)


# In[42]:


for r in x:
    print(r)


# In[43]:


print(y)


# In[44]:


for r in y:
    for v in r:
        print(v)


# In[ ]:




