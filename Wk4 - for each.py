word = 'Python'

for letter in word:
    print(letter)

for char in word:
    print(char, end=' ')

home_price = '$300,000'
cleaned = ''
for char in home_price:
    if char != '$' and char != ',':
        cleaned += char

clean_price = float(cleaned)
if clean_price <= 300000:
    print('Doable...')
else:
    print('Too expensive')
