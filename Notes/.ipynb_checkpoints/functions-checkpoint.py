#!/usr/bin/env python
# coding: utf-8

# In[2]:


def my_firstfunction():
    print("hello world")


# In[4]:


my_firstfunction()


# In[5]:


def vikas():
    print("hii vikas")


# In[6]:


vikas()


# In[11]:


def my_name(fname):
    print("virat"+fname)
    print("sanjay"+fname)


# In[12]:


my_name("kohli")


# In[22]:


def full_name(fname,lname):
    print(fname+"@"+lname)


# In[21]:


full_name("virat","rohit")


# In[25]:


#print a multiplication table by defining a function
def multiplication_table(number, up_to=10):
    print(f"multiplication table {number}")
    for i in range(1, up_to+1):
        result=number*i
        print(f"{number} X {i} = {result}")
multiplication_table(7)


# In[ ]:




