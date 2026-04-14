# write a program that takes 5 inputs from user and give their product and sum
sum=0
prd=1
i=1
while i<=5:
    num=int(input("Enter number:"))
    sum=sum+num
    prd=prd*num
    i=i+1
print(sum)
print(prd)
