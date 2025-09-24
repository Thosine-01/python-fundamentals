name = ['tobi', 'yetunde', 'tantoluwa', 'rahman', 'bosun']
print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])

message = 'hello, how are you doing'
print(f'{message} {name[0].title()}')
print(f'{message} {name[1].title()}')
print(f'{message} {name[2].title()}')
print(f'{message} {name[3].title()}')
print(f'{message} {name[4].title()}')

#adding and removing list element
#adding list element make use of methods such as append(), insert()
car = ['bugati', 'ferary', 'lambogini',]
print(car)
car.append('benz')
print(car)

car.insert(1, 'toyota')
print(car)

#removing list element making use of the element like del, pop, delete
food = ['rice', 'bean', 'corn', 'yam', 'casava', 'noddles', 'garri', 'potato', 'amala', 'fufu']
print(food)
del food[3]
print(food)
#using the pop()
popedItem = food.pop()

print(food)
print(popedItem)

#using the remove()
food.remove('bean')
print(food)

#Organizing a list
#sort(), sort(reverse = true) -> permanent sorting
#sorted(the_list), .reverse() -> temporal sorting
