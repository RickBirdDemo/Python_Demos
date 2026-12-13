age = int( input('Enter age: ') )
cash = float( input('Enter cash: ') )

if age >= 16:
    print('You are old enough to drive')
    print('Another line...')
else:
    print('You are too young to drive.')

if age >= 21 and cash >= 10:
    print('Welcome to the club!')
else:
    print("You must be 21 and have the cover")

if age >= 21 or cash >= 100000:
    print('Welcome to the club')  # Bieber
else:
    print('You must be 21 or pay us 100,000')