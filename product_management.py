
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
        self.sales_history = []

    def sell(self, quantity):
        if quantity <= 0:
            print("تعداد فروش باید بیشتر از صفر باشد.")
        elif self.stock >= quantity:
            self.stock -= quantity
            self.sales_history.append(quantity)
            print(f"{quantity} عدد از محصول {self.name} فروخته شد.")
        else:
            print("موجودی محصول کافی نیست.")

    def total_sold(self):
        return sum(self.sales_history)

    def __str__(self):
        return (f"نام محصول: {self.name}\n"
                f"قیمت: {self.price}\n"
                f"موجودی فعلی: {self.stock}\n"
                f"مجموع فروش: {self.total_sold()}")

    def __add__(self, other):
        return self.stock + other.stock


product1 = Product("Laptop", 50000000, 10)
product2 = Product("Mouse", 500000, 20)

product1.sell(2)
product1.sell(3)

product2.sell(5)
product2.sell(2)

print("\nاطلاعات محصول اول:")
print(product1)

print("\nاطلاعات محصول دوم:")
print(product2)

total_stock = product1 + product2
print("\nمجموع موجودی دو محصول:", total_stock)
