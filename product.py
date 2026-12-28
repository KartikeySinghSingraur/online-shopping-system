products = []

def add_product(name, price):
    products.append({"name": name, "price": price})
    print("Product added successfully!")

def display_products():
    for product in products:
        print(product)

add_product("Laptop", 50000)
add_product("Mobile", 20000)

display_products()