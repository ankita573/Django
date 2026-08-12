##collection of list staring with number and then 0
#my_list = [1, 0, 2, 0, 3, 0] then shift all the 0's 
# to the end of the list without changing the order 
# of non-zero elements. The output should be [1, 2, 3, 0, 0, 0].
list1 = [1, 0, 2, 0, 3, 0]
def shift_zeros_to_end(lst):
    non_zero_elements = [x for x in lst if x != 0]
    zero_count = lst.count(0)
    return non_zero_elements + [0] * zero_count

result = shift_zeros_to_end(list1)
print(result)


