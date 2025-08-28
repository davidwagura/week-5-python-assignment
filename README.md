# 🐍 Python OOP Assignment

## 📌 Assignment 1: Design My Own Class
Created a **Smartphone** class that inherited from a base **Device** class.  
This demonstrated:
- **Attributes** (brand, model, storage, battery)
- **Methods** (call, charge, optimize)
- **Constructors** for unique initialization
- **Encapsulation** using a private method (`__optimize_battery`)
- **Inheritance** (`Smartphone` extended `Device`)

### Example Usage:
```python
phone1 = Smartphone("Apple", "iPhone 15", "256GB", 80)
print(phone1.call("0712345678"))
print(phone1.charge(20))
print(phone1.optimize())
