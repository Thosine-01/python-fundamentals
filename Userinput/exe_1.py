rental_car = input('what kind of rental car they would like?')
print(f'let me see if i can find you a {rental_car}')

Number = int(input('give me your number'))
if Number % 10 == 0:
    print('Your number is a multiple of 10,')
else:
    print('Your number is not a multiple of 10,')