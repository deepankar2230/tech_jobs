#!/usr/bin/env python
# coding: utf-8

# In[3]:


# fundamentals of python
# comments will be 2 types
# 1.single line comments(#)
# 2.mukti line comments(""" """)


# In[4]:


5+4


# In[5]:


9-5


# In[6]:


2*2


# In[7]:


9/3


# In[8]:


#variables
# it is a container it holds the value or datatype


# In[9]:


x=8
name="amreen"
age=20


# In[10]:


#datatypes
# 1.integer
# 2.float
# 3.string
# 4.boolean
# 5.complex


# In[11]:


# 1.integer
# whole numbers without decimals that may be +ve or -ve
#ex:
x=8
print(x)
print(type(x))           #to know the datatype of a variable we can use type keyword


# In[12]:


y=-89
print(y)
print(type(y))


# In[13]:


# 2.float
# whole numbers with decimals that may be +ve or -ve


# In[14]:


x=-36.21
print(x)
print(type(x))


# In[15]:


# 3.string
# collection of numbers or characters if it will be in " "


# In[16]:


x="-63.21"
print(x)
print(type(x))


# In[17]:


print(name)


# In[18]:


print(type(name))


# In[19]:


# 4.boolean
# it will be true or false


# In[21]:


x=False
print(x)
print(type(x))


# In[22]:


# 5.complex
#it will consists real part and imaginary part
#ex: a+bj


# In[23]:


x=8+9j
print(x)
print(type(x))


# In[36]:


#type casting
#converting one data type to other datatype
x=89
xyz=-65.21
abc="-45"


# In[26]:


print(x)
print(type(x))


# In[29]:


#converting int to float
convertinginttofloat=float(x)
print(convertinginttofloat)
print(type(convertinginttofloat))


# In[30]:


#converting int to string
convertinginttostr=str(x)
print(convertinginttostr)
print(type(convertinginttostr))


# In[31]:


print(xyz)
print(type(xyz))


# In[32]:


#converting float to int
convertingfloattoint=int(xyz)
print(convertingfloattoint)
print(type(convertingfloattoint))


# In[33]:


#converting float to str
convertingfloattostr=str(xyz)
print(convertingfloattostr)
print(type(convertingfloattostr))


# In[34]:


print(abc)
print(type(abc))


# In[37]:


#converting str to int
convertingstrtoint=int(abc)
print(convertingstrtoint)
print(type(convertingstrtoint))


# In[38]:


#converting str to float
convertingstrtofloat=float(abc)
print(convertingstrtofloat)
print(type(convertingstrtofloat))


# In[41]:


age=21
print(age)


# In[42]:


#input()
#it is used to seek information from the user


# In[47]:


age=int(input("enter your age:"))
print(age)
print(type(age))


# In[48]:


#string formatting methods
# 3 types of methods
# 1.%operator
# 2..format
# 3.f string


# In[49]:


# 1.%operator
# string-----%s
# integer----%d
# float------%f


# In[53]:


name="amreen"
age=14
# print("hii amreen this is your age 14 years")
print("hii %s this is your age %d years"%(name,age))


# In[56]:


print("hello welcome %s and your age is %d years"%(name,age))


# In[57]:


discount=8.36
print("the discount price is %f"%discount)


# In[61]:


# 2..format
name="amreen"
age=14
print("hii {} and this is your age {} years".format(name,age))


# In[62]:


# 3.f string
print(f"hii {name} and this is your age {age} years")


# In[63]:


9/3


# In[64]:


9%3


# In[77]:


marks=34
if marks>=35:
    print("pass")
else:
    print("fail")


# In[74]:


marks=int(input("enter your marks:"))
if marks>=35:
    print("pass")
else:
    print("fail")


# In[ ]:


56

