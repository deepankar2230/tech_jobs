#!/usr/bin/env python
# coding: utf-8

# In[1]:


#for loop
#iteration
#loop will runs until reach the last item
#after reaching the last item loop will automatically terminates


# In[2]:


#range
#syntax:range(start,stop,inc/dec)


# In[4]:


a=list(range(5))            #starts from 0 
print(a)


# In[5]:


b=tuple(range(5))
print(b)


# In[6]:


x=range(1,10)
print(x)


# In[7]:


for x in range(8):
    print(x)


# In[9]:


#conditional satatements
marks=34
if marks>=35:
    print("pass")
else:
    print("fail")


# In[10]:


6/2      #coefficient as result


# In[11]:


6%2      #remainder as the result


# In[16]:


number=int(input("enter your number"))
if number%2==0:
    print("even number")
else:
    print("odd number")


# In[17]:


# take range of numbers upto 50 and print only even numbers from that range


# In[21]:


#3 conditions
no=-5
if no>0:
    print("+ve number")
elif no==0:
    print("number =0")
else:
    print("-ve number")


# In[22]:


#write a program for eligible for vote or not


# In[23]:


#nested for loop:
#for each iteration of outer loop inner loop will execute completely


# In[24]:


#while loop:
# 1.initiating the counter
# 2.condition
# 3.expression
# 4.inc/dec


# In[25]:


count=0                         # 1.initiating the counter
while count<10:                    # 2.condition
    print("amreen")             # 3.expression
    count+=1                     # 4.inc/dec


# In[30]:


table=5
count=1
while count<=10:
#     print(f"{table} * {count}={table*count}")
      print("%d X %d ="%(table,count),(table*count))
      count+=1


# In[ ]:




