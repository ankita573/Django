num=int(input("enter the integer number"))
prime_factors=[]
for i in range(2,num+1):
    while num%i==0:
        prime_factors.append(i)
        num//=i
print("The prime factors are:",prime_factors)

