str1 = 'w3resource'
i = 0
j = len(str1) - 1

while (i < j):
    str1[i], str1[j] = str1[j], str1[i]
    i += 1
    j -=1

print(str1)