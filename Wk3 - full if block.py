age = int( input('Enter age: ') )
cash = float( input('Enter cash: ') )

if age >= 21 and cash >= 10:
    print('Welcome to the club!')
elif cash >= 10:
    print('Come back when you are 21')
else:
    print('Come back when you have the cover charge')