 #  a list contains 8 distinct numbers from 0-n find the missing number using sum dont use sum function
list1 = [0, 1, 2, 3, 4, 5, 6, 7]
n=len(list1)
expected_sum = n * (n - 1) // 2
actual_sum = 0
for x in list1:
    actual_sum += x
missing_number = expected_sum - actual_sum
print(missing_number)

#wap to remove dublicate eliments while preserving their first occurence order without using set
list2 = [1, 2, 2, 3, 4, 4, 5]
unique_list = []
for item in list2:
    if item not in unique_list:
        unique_list.append(item)
        
print(unique_list)