num1=int(input("Enter the first number of list1"))
num2=int(input("Enter the second number of list1"))
list1=[]
list1.append(num1)
list1.append(num2)

num3=int(input("Enter the first number of list2"))
num4=int(input("Enter the second number of list2"))
list2=[]
list2.append(num3)
list2.append(num4)

merge=list1 + list2



merge_sorted = sorted(merge)

maximum_number= max(merge_sorted)
minimum_number = min(merge_sorted)


print("list no1 elements",list1)
print("list no2 elements",list2)
print("list merge elements",merge)
print("list sorted elements",merge_sorted)
print("The maximum number is",maximum_number)
print("The minimum number is",minimum_number)

