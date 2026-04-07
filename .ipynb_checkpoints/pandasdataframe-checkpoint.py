#!/usr/bin/env python
# coding: utf-8

# # pandas

# In[1]:


#pandas dataframe
import pandas as pd


# In[14]:


a=["vasavi",32,"f"],["amreen",54,"f"],["deepankar",47,"m"]
df=pd.DataFrame(a)
print(df)


# In[15]:


#column index
df=pd.DataFrame(a,columns=["name","marks","gender"])
print(df)


# In[19]:


#row index
df=pd.DataFrame(a,columns=["name","marks","gender"],index=["a","b","c"])
print(df)


# In[20]:


print(df)


# In[24]:


# #adding a new column
# df["sal"] = pd.Series([1000,2000,3000])
# df


# In[27]:


max_marks=df["marks"].max()
print(max_marks)


# In[28]:


#average of marks
avg_marks=df["marks"].mean()
print(avg_marks)


# In[29]:


#sum of marks
sum_marks=df["marks"].sum()
print(sum_marks)


# In[32]:


#length of marks
length=len(df["marks"])


# In[33]:


print(length)


# In[34]:


average=sum_marks/length
print(average)


# In[35]:


#describe()
print(df.describe())


# In[36]:


#describe for sprcific column
df["marks"].describe()


# In[37]:


#creating a dataframe by using dictionary
import numpy as np


# In[40]:


data1={"A":[1,2,3,4,np.nan,np.nan,7,8,np.nan,9],
      "B":[11,12,np.nan,np.nan,15,16,np.nan,np.nan,19,20],
      "C":[21,22,23,np.nan,np.nan,26,np.nan,28,np.nan,30]}
data=pd.DataFrame(data1)
print(data)


# In[41]:


#filling null values in column A
data["A"].fillna(method="ffill")


# In[42]:


print(data)


# In[44]:


data[data>10]


# In[45]:


print(data)


# In[46]:


data1=data.copy()
data1[data1>16]= -data1
print(data1)


# In[47]:


data2=data1[0:6]
print(data2)


# In[48]:


#dropping null values
data1.dropna(how="any")


# In[49]:


data1.isna()


# In[50]:


print(data1)


# In[52]:


print(data1["A"].unique().sum())


# In[53]:


# df1=
# df2=
# df3=
# var=[df1,df2,df3]
# result=pd.concat(var,axis=0,axis=1)
# print(result)


# In[54]:


# result=pd.concat([df1,df3],axis=1,join="inner")
# print(result)


# In[55]:


# #merge
# df1=common column:name
# df2=common column:name
# result=pd.merge(df1,df2,on="name")


# In[ ]:




