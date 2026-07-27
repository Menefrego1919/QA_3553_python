class Product:
    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    def buy(self, amount):
        if self.quantity >= amount:
            self.quantity = self.quantity - amount
        else:
            return "Not enough products"
console = Product('xbox series x 500gb',2200,25)
phone = Product('Pixel 10 pro 512gb',3899,10)
print(console.buy(1))
print("Остаток товара:", console.quantity)
print(phone.buy(11))
print("Остаток товара:", phone.quantity)