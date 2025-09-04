
list=[89,67,10,46,38,50]
#print(max(list))
largest=list[0]
for number in list:
    if number>largest:
        largest=number
print(largest)