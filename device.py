# Base class
class Device:
    def __init__(self, brand, model):
        self._brand = brand       # Encapsulation (protected attribute)
        self._model = model

    def get_info(self):
        return f"{self._brand} {self._model}"


# Derived class
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # Inheritance from Device
        self.storage = storage
        self.battery = battery

    def call(self, number):
        return f"📞 Calling {number} from {self.get_info()}..."

    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        return f"🔋 Battery charged to {self.battery}%"

    # Example of encapsulation (private method)
    def __optimize_battery(self):
        return "Battery performance optimized internally ⚡"

    def optimize(self):
        return self.__optimize_battery()


# Create objects
phone1 = Smartphone("Apple", "iPhone 15", "256GB", 80)
phone2 = Smartphone("Samsung", "Galaxy S23", "512GB", 65)

print(phone1.call("0712345678"))
print(phone2.charge(30))
print(phone1.optimize())   # Calls private method indirectly
