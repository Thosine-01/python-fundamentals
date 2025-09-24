
person_1 = {
    'first_name': 'Oladirin',
    'last_name': 'Mary',
    'age': 25,
    'city': 'Akure',
}

person_2 = {
    'first_name': 'Lawal',
    'last_name': 'Tomisin',
    'age': 25,
    'city': 'Akure',
}

person_3 = {
    'first_name': 'Gimah',
    'last_name': 'Olatubosun',
    'age': 25,
    'city': 'Akure',
}

people = [person_1, person_2, person_3]
print(people)

for peep in people:
    print(peep)

cities ={
    'Akure':{
        'country': 'Nigeria',
        'population': 200000,
        'facts':'indigens are family oriented'
    },
    'Niarobi':{
        'country': 'Kenya',
        'population': 1000000,
        'facts':'This city is the capital of kenya'
    },
    'CapeTown':{
        'country': 'South Africa',
        'population': 2000000,
        'facts': 'This city is full of beautiful people'
    }
}
for city, city_info in cities.items():
    print(f"\tcity: {city.title()}")
    print(f"\tcity_info: {city_info}")