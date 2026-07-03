class ShoppingCart(object):
    def __init__(self):
        self.items = []
    def add_item(self,name, price, count):
        result = False
        for item in self.items:
            if item["name"] == name:
                item["count"] = item["count"] + count
                result = True
                break
        if not result:
            new_item = {"name":name,"price":price,"count":count}
            self.items.append(new_item)
    def get_total(self):
        total_price = 0
        for item in self.items:
            total_price = total_price + item["price"] * item["count"]
        return total_price
    def filter_expensive(self,threshold):
        result = []
        for item in self.items:
            if item["price"] > threshold:
                result.append(item["name"])
        return result
cart = ShoppingCart()
cart.add_item("苹果", 5, 2)
cart.add_item("香蕉", 3, 5)
cart.add_item("苹果", 5, 3)
print(cart.get_total())
print(cart.filter_expensive(4))