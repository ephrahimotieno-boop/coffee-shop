# debug.py
from customer import Customer
from coffee import Coffee
from order import Order

# Create customers and coffees
alice = Customer("Alice")
bob = Customer("Bob")
charlie = Customer("Charlie")

espresso = Coffee("Espresso")
latte = Coffee("Latte")
cappuccino = Coffee("Cappuccino")

# Create orders
alice.create_order(espresso, 4.5)
alice.create_order(latte, 5.0)
bob.create_order(espresso, 4.0)
bob.create_order(espresso, 4.5)
charlie.create_order(latte, 6.0)
alice.create_order(espresso, 4.5)

# Test relationships
print(f"{alice.name} has ordered: {[c.name for c in alice.coffees()]}")
print(f"{espresso.name} ordered by: {[c.name for c in espresso.customers()]}")
print(f"Espresso average price: {espresso.average_price():.2f}")
print(f"Most aficionado of Espresso: {Customer.most_aficionado(espresso).name}")

# Try invalid inputs (should raise exceptions)
try:
    invalid_cust = Customer("")
except ValueError as e:
    print("Caught error:", e)

try:
    invalid_coffee = Coffee("AB")
except ValueError as e:
    print("Caught error:", e)