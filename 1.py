# Problem 1: Find the sum of all multiples of 3 and 5 below 1000

list3 = []
list5 = []

# Find all multiples of 3 and 5 below 1000
for i in range(int(1000/3) + 1):
    list3.append(i*3)

for i in range(int(1000/5)):
    list5.append(i*5)

# Add multiples of 3 and 5 below 1000, checking for common multiples of both 3 and 5
sum = 0
for num in list3:
    sum += num
for num in list5:
    if num in list3:
        pass
    else:
        sum += num


print(sum)