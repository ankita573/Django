lower=1
upper=1001
for num in range(lower, upper + 1):
    order = len(str(num))
    sum =0
    temp = num
    while temp >0:
        digit = temp %10
        sum+= digit ** order
        temp //=10
        if num == sum:
            print(num)
            print("The number is an Armstrong number")
        else:
            print("the number is not an Armstrong number")
            #wap prime factorial 