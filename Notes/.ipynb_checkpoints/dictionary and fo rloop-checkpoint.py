#!/usr/bin/env python
# coding: utf-8

# In[1]:


#dictionary{}
#combination of keys and values
# unordered
# indexed(indexing through keys)
# mutable
# itearable
# no duplicates
# it doesnt allow duplicates at key level
# it allows duplicates at value level
# uses{}


# In[2]:


#creating a ditionary
playerdetails={"name":"viratkohli","runs":13000,"age":36,"hs":254}
print(playerdetails)
print(type(playerdetails))


# In[3]:


#access the keys
playerdetails.keys()


# In[5]:


#access values
playerdetails.values()


# In[6]:


#adding a keyvalue pair
playerdetails["jerseyno"]=18


# In[8]:


print(playerdetails)


# In[9]:


#accesing values from dict
print(playerdetails["age"])


# In[10]:


print(playerdetails["hs"])


# In[11]:


#removing elements
playerdetails.pop("hs")


# In[12]:


print(playerdetails)


# In[13]:


#iteration
for x in playerdetails:
    print(x)


# In[14]:


#loop
# repeated execution of a set of statements
#conditional loop
#repeated execution of a set of statments until the condition stays true


# In[15]:


#for loop
# iteration
# loop will execute until reach the last item
# after reach the last item loop will automatically terminates


# In[16]:


emplist=["virat","kohli","rohit","sky"]
print(emplist)


# In[17]:


for x in emplist:
    print(x)


# In[18]:


emplist=["virat","kohli","rohit","sky"]
for y in emplist:
    print("hii there welcome to my birthday party:",y)


# In[35]:


stumarks=[87,54,36,45]
total=0
for x in stumarks:
    total=total+x
    print("the sum is %d the average %f"%(total,total/len(stumarks)))


# In[38]:


# print a multiplication table by using for loop


# In[39]:


#nested for loop
#loop inside a loop
#we have two loops inner loop and outer loop
#each iteration of outer loop inner loop will execute completely


# In[40]:


x=["a","b","c","d"]
y=["p","q","r","s"]
for i in x:          #outer loop
    for j in y:      #inner loop
        print(i,j)


# In[ ]:




