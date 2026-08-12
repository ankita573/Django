#wap to remove dublicate eliments while preserving their first occurence order without using set
list1 = [1, 2, 2, 3, 4, 4, 5]
unique_list = []
for item in list1:
    if item not in unique_list:
        unique_list.append(item)
        
print(unique_list)