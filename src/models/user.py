class User:
    def __init__(self, name, email):
        self.name = name
    
        try:
            if "@" not in email:
                raise ValueError("Неверный формат email")     
            self.email = email       
        except ValueError as e:
            print(e)
            self.email = ""

    def get_info(self):
        return f"Пользователь: {self.name}, Email: {self.email}"    
    