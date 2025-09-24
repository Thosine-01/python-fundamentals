class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print(f'Restaurant type : {self.restaurant_name} and it has 2 cuisines {self.cuisine_type}')

    def open_restaurant(self):
        print(f'Restaurant {self.restaurant_name} is open')

    def read_served_restaurants(self):
        print(f'Restaurant {self.restaurant_name} have served {self.number_served} customers')

    def set_number_service(self, number_customers):
        self.number_served = number_customers

    def increase_number_service(self, count):
        print(f"We've served more customers wait for the update....")
        self.number_served += count


restaurant = Restaurant('Item7', 'Sushi Bar')

print(f'The restaurant name is {restaurant.restaurant_name}')
print(f'The cuisine type is {restaurant.cuisine_type}')
restaurant.describe_restaurant()
restaurant.open_restaurant()
restaurant.set_number_service(40)
restaurant.read_served_restaurants()
restaurant.increase_number_service(10)
restaurant.read_served_restaurants()
restaurant.increase_number_service(100)
restaurant.read_served_restaurants()

# Working with Class and Instances

