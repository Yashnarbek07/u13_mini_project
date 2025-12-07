


# Menu
# 1. Product list
# 2. Product rasmiylashtirish
# 3. Savatchadagi narsalar
# 4. Exit



class Products:
    def __init__(self, name, price, qty):#
        self.name = name
        self.price = price
        self.qty = qty

class Catalog:
    def __init__(self, name):
        self.name = name
        self.products = []

class Order:
    orders = []
    def __init__(self, product, qty ):
        self.product = product
        self.qty = qty
        Order.orders.append(self)


product1 = Products("Banana", 15000, 2)
product2 = Products("Apple", 12000, 15)
product3 = Products("Watermelon", 40000, 1)

c1 = Catalog("Catalog-1")
c1.products = [product1,product2, product3]

for i in c1.products:
    print(f"Fruit - {i.name}, Price - {i.price}, Quantity - {i.qty}")


or1 = Order(product1, 20)
or2 = Order(product2, 15)

for i in (or1,or2):
    print(f"{i.product.name}, {i.qty}")
