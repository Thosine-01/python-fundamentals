
#active = True
#while active:
    #pizza_toppings = input("Enter pizza toppings: ")
    #if pizza_toppings == 'quit':
        #active = False
    #else:
        #print(f'I will add {pizza_toppings} to your pizza toppings.')



age = int(input("Enter your age: "))
while age:
    if age < 3:
        print('the ticket is free')
    elif age >= 3 | age < 12:
        print('the ticket is $10')
    else:
        print('the ticket is $15')
    break