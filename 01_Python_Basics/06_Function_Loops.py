
from util import print_my_product, calculate_total_value, calculate_price_after_gst

# Create a list of dictionaries with product and their price, quantity, category
products = [
    {"product": "Apple", "price": 0.5, "quantity": 10, "category": "Fruit"},
    {"product": "Banana", "price": 0.3, "quantity":  20, "category": "Fruit"},
    {"product": "Carrot", "price": 0.2, "quantity": 15, "category": "Vegetable"},
    {"product": "Broccoli", "price": 0.8, "quantity": 5, "category": "Vegetable"},
    {"product": "Chicken", "price": 5.0, "quantity": 2, "category": "Meat"},
    {"product": "Beef", "price": 7.0, "quantity": 3, "category": "Meat"},
]

#Print product record by record
print_my_product(products)
print(calculate_total_value(products[0]))
print(calculate_price_after_gst(products[1]))

# If you get JSON data we can use the JSON module to convert it to a python object
import json
#Example JSON data
json_data = '''
[
    {"product": "Apple", "price": 0.5, "quantity": 10, "category": "Fruit"},
    {"product": "Banana", "price": 0.3, "quantity": 20, "category": "Fruit"},
    {"product": "Carrot", "price": 0.2, "quantity": 15, "category": "Vegetable"},
    {"product": "Broccoli", "price": 0.8, "quantity": 5, "category": "Vegetable"},
    {"product": "Chicken", "price": 5.0, "quantity": 2, "category": "Meat"},
    {"product": "Beef", "price": 7.0, "quantity": 3, "category": "Meat"}
]
''' 

products_from_json = json.loads(json_data)
print_my_product(products_from_json)
print(calculate_total_value(products_from_json[0]))