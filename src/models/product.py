class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.quantity = quantity

        try:
            if price < 0:
                raise ValueError("Цена не может быть отрицательной")
            self.price = price
        except ValueError as e:
            print(e)
            self.price = 0

        try:
            if quantity < 0:
                raise ValueError("Количество товара не может быть меньше нуля!")
            self.quantity = quantity
        except ValueError as e:
            print(e)
            self.quantity = 0        
            

    def get_total_price(self):
        return self.price * self.quantity
    
    def __str__(self):
        return f"Товар: {self.name}, Цена: {self.price} руб., Количество: {self.quantity}"
        
    def __repr__(self):
        return f"Product('{self.name}', {self.price}, {self.quantity})"   
    
    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplementedError
        return self.price < other.price 
    
    def __eq__(self, other):
        if not isinstance(other, Product):
            return False
        return self.name == other.name and self.price == other.price
    
    def check_stock():
        pass 

    def update_stock():
        pass

    def calculate_shipping():
        def get_category():
            pass
        
    

    