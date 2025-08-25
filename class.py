# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"


# Derived class (Inheritance)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.storage = storage
        self.battery = battery

    def make_call(self, number):
        print(f" Calling {number} from {self.info()}...")

    def charge(self, amount):
        self.battery += amount
        print(f" {self.info()} charged to {self.battery}%.")

    # Encapsulation: private method
    def __optimize_battery(self):
        print(" Optimizing battery usage...")

    def use_phone(self):
        print(f" Using {self.info()} with {self.storage}GB storage.")
        self.__optimize_battery()  # Encapsulation in action


# Example usage
phone1 = Smartphone("Samsung", "Galaxy S25", 256, 80)
phone1.use_phone()
phone1.make_call("123-456-7890")
phone1.charge(15)
