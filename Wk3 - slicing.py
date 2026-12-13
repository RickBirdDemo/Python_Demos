numbers = [5, 13, 7, 9, 11, 6, 8]
part = numbers[2 : 5]
part = numbers[:5]
part = numbers[2:]
print(part)

num = int( input('Enter number: ') )

if num in numbers:
    print('Found it!')

if num not in numbers:
    print('Not in the list')