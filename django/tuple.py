 # wap that expect a tuple of intergers and return a new tuple all duplicate elements unique elements second largest and second smallest frequency of all elements
t=[1,2,3,4,5,6,7,8,9,10,1,2,3,4,5]
unique_elements = tuple(set(t))
print("Unique elements:", unique_elements)
duplicate_elements = tuple(x for x in set(t) if t.count(x) > 1)
print("Duplicate elements:", duplicate_elements)
t.sort()
print("second largest element ",t[-2])
print("second smalest element ",t[2])
count=0
x=t[-2]
for i in t:
    if i==x:
        count+=1
print("Frequency of the second largest element:", count)
count1=0
y=t[2]
for i in t:
    if i==y:
        count1+=1
print("Frequency of the second smallest element:", count1)

#wap to armstrong number 
