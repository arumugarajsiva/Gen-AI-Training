#Function
def print_my_product(products):
    for product in products:
        print(f"Product: {product['product']}, Price: {product['price']}, Quantity: {product['quantity']}, Category: {product['category']}")

def calculate_total_value(product):
    if product['category'] == 'Fruit':
        product['price'] = product['price'] * product['quantity'] * 0.9  # 10% discount for fruits
    elif product['category'] == 'Vegetable':
         product['price'] = product['price'] * product['quantity'] * 0.95  # 5% discount for vegetables
    elif product['category'] == 'Meat':
        product['price'] = product['price'] * product['quantity'] * 1.1  # 10% increase for meat
    return product

def calculate_price_after_gst(product):
    gst_rates = {
        'Fruit': 0.05,
        'Vegetable': 0.02,
        'Meat': 0.10,
    }
    gst_rate = gst_rates.get(product['category'], 0)
    return product['price'] * (1 + gst_rate)