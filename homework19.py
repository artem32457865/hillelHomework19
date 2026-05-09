class Product:
    def __init__(self, name, price):
        self.name=name
        self.price=price


class Order:
    def __init__(self):
        self.products={}

    def add_product(self, product, count=1):
        if product in self.products:
            self.products[product]+=count
        else:
            self.products[product]=count

    @property
    def total_price(self):
        total=0

        for product, count in self.products.items():
            total+=product.price*count

        return total


p1=Product("Phone", 20000)
p2=Product("Laptop", 50000)

order=Order()

order.add_product(p1, 2)
order.add_product(p2)

print(order.total_price)