age = int( input('Enter age: ') )

if age >= 21:
    cash = float( input('Enter cash: ') )
    if cash >= 10:
        print("Welcome to the club!")
    else:
        print('Come back when you have the cover')
else:
    print('Come back when you are 21')



