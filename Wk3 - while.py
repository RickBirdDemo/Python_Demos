answer = 'y'

while answer == 'y':   # TWO equal signs for comparison
    print('yes')
    answer = input('Do again (y/n)? ')

temp = int( input('Enter temperature: ') )
while temp < 72 or temp > 80:
    if temp > 80:
        print('air conditioner is running...')
    elif temp < 72:
        print('heater is running')

    temp = int( input('Enter temperature: ') )