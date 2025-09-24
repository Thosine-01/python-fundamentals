favorite_pizza = ['pepperoni', 'cheese', 'margherita']
for pizza in favorite_pizza:
    print(f'I really love {pizza.title()}')
print('Honestly I really love my favourite pizza, i whish i could eat them everyday n/ zi really love pizza')

# Numerical List
for value in range(1, 11):
    print(value)

# Using range to make list of number
number = list(range(1, 11))
print(number)

# Print Square of number from 1 to 10
squares = []
for value in range(1,11):
    square = value ** 2
    squares.append(square)
    print(squares)

# print cubes of first 10 number
cubes = []
for value in range(1,11):
    cube = value**3
    cubes.append(cube)
    print(cubes)
