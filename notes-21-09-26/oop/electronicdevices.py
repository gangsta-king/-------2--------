class device:
    def __init__(self,name,price,stock,warranty_period):
        self.name = name
        self.price = price
        self.stock = stock
        self.warranty_period = warranty_period
    def display_info(self):
        print(f"Device Name: {self.name}",f"Price: {self.price}",f"Stock: {self.stock}",f"Warranty Period: {self.warranty_period}",sep='\n')
    def __str__(self):
        print(f"Device Name: {self.name}",f"Price: {self.price}",f"Stock: {self.stock}",f"Warranty Period: {self.warranty_period}",sep='\n')
    def apply_discount(self,discount_percentage):
        return self.price - (self.price * discount_percentage / 100)
    def is_available(self,amount):
        return True if amount <= self.stock else False
    def reduce_stock(self,amount):
        if self.is_available(amount):
            self.stock -= amount
            print(f"Stock reduced by {amount}. New stock: {self.stock}")
        else:
            print("Insufficient stock available.")


class Smartphone(device):
    def __init__(self,name,price,stock,warranty_period,screen_size,battery_life):
        super().__init__(name,price,stock,warranty_period)
        self.screen_size = screen_size
        self.battery_life = battery_life
    def __str__(self):
        super().__str__()
        print(f"Screen Size: {self.screen_size}",f"Battery Life: {self.battery_life}",sep='\n')
    def make_call(self,number):
        print(f"Making a call to {number} from {self.name}.")
    def install_app(self):
        print(f"Installing app on {self.name}.")
    def display_info(self):
        super().display_info()
        print(f"Screen Size: {self.screen_size}",f"Battery Life: {self.battery_life}",sep='\n')

class Laptop(device):
    def __init__(self,name,price,stock,warranty_period,ram_size,processor_speed):
        super().__init__(name,price,stock,warranty_period)
        self.processor = processor_speed
        self.ram = ram_size
    def __str__(self):
        super().__str__()
        print(f"Processor: {self.processor}",f"RAM: {self.ram}",sep='\n')
    def run_program(self,program_name):
        print(f"Running {program_name} on {self.name}.")
    def use_keyboard(self):
        print(f"{self.name} is connecting to Wi-Fi.")
    def display_info(self):
        super().display_info()
        print(f"Processor: {self.processor}",f"RAM: {self.ram}",sep='\n')

class Tablet(device):
    def __init__(self,name,price,stock,warranty_period,screen_resolution,weight):
        super().__init__(name,price,stock,warranty_period)
        self.screen_resolution = screen_resolution
        self.stylus_support = weight
    def __str__(self):
        super().__str__()
        print(f"Screen Resolution: {self.screen_resolution}",f"Stylus Support: {self.stylus_support}",sep='\n')
    def browse_internet(self):
        print(f"Drawing on {self.name}.")
    def use_touchscreen(self):
        print(f"Watching video on {self.name}.")
    def display_info(self):
        super().display_info()
        print(f"Screen Resolution: {self.screen_resolution}",f"Stylus Support: {self.stylus_support}",sep='\n')

class Card:
    pass

class Cart:
    def __init__(self):
        self.items = []
        self.total_price = 0.0

    def add_device(self, device, amount):
        if device.is_available(amount):
            self.items.append((device, amount))
            self.total_price += device.price * amount
            print(f"Added {amount} of {device.name} to the cart.")
        else:
            print(f"Cannot add {amount} of {device.name}. Insufficient stock.")

    def remove_device(self, device, amount):
        for i, (dev, qty) in enumerate(self.items):
            if dev == device:
                if amount >= qty:
                    self.total_price -= dev.price * qty
                    self.items.pop(i)
                    print(f"Removed all of {device.name} from the cart.")
                else:
                    self.items[i] = (dev, qty - amount)
                    self.total_price -= dev.price * amount
                    print(f"Removed {amount} of {device.name} from the cart.")
                return
        print(f"{device.name} is not in the cart.")

    def get_total_price(self):
        return self.total_price

    def print_items(self):
        print("\n--- Cart Items ---")
        for device, amount in self.items:
            print(f"- {device.name} (Qty: {amount}): ${device.price * amount:.2f}")
        print(f"Total Price: ${self.get_total_price():.2f}\n")

    def checkout(self):
        for device, amount in self.items:
            if not device.is_available(amount):
                print(f"Checkout failed. Insufficient stock for {device.name}.")
                return
        
        print("\n--- Receipt ---")
        for device, amount in self.items:
            device.reduce_stock(amount)
            print(f"- {device.name} x {amount}: ${device.price * amount:.2f}")
        
        print(f"Total Paid: ${self.get_total_price():.2f}")
        print("Checkout complete. Thank you!")
        self.items.clear()
        self.total_price = 0.0



phone = Smartphone("iPhone 13", 799.99, 10, "12 Months", "6.1 inches", "18 hours")
cart = Cart()
cart.add_device(phone, 2)
cart.print_items()
cart.checkout()