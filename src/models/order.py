class Order:
    def __init__(self, user, products):
        self.user = user
        self.products = products
        

    def add_product(self, product):
        try:
            if product not in self.products:
                raise KeyError("Товар не найден в списке")
        except KeyError as e:
            print("Ошибка при создании заказа", e)


    
   