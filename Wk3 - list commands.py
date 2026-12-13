my_list = []
my_numbers = [2.1, 4.2, 6.3, 8.4]

print(my_numbers)
print(my_numbers[2])
print(my_numbers[-1])

# add items
my_numbers.append(13.4)
my_numbers.insert(2, 33.3)
print(my_numbers)

# remove items
last = my_numbers.pop()
print("Last number:", last)
my_numbers.remove(6.3)
print(my_numbers)

# find index of a value
location = my_numbers.index(4.2)
print(f'\nlocation of 4.2 is {location}')

# use list functions
largest = max(my_numbers)
# names = ['Tom', 'Ani', 'Tami', 'Bob', 'Glen']
# largest = max(names)
smallest = min(my_numbers)
my_numbers.sort()
print(largest)
print(smallest)
print(my_numbers)