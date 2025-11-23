# customer.py
class Customer:
    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise ValueError("Name must be a string")
        if not (1 <= len(value) <= 15):
            raise ValueError("Name must be between 1 and 15 characters")
        self._name = value

    def orders(self):
        from order import Order  # Import inside method
        return [order for order in Order.all if order.customer is self]

    def coffees(self):
        return list({order.coffee for order in self.orders()})

    def create_order(self, coffee, price):
        from order import Order  # Import here to avoid circular import
        return Order(self, coffee, price)

    @classmethod
    def most_aficionado(cls, coffee):
        from order import Order
        orders = [o for o in Order.all if o.coffee is coffee]
        if not orders:
            return None
        spending = {}
        for order in orders:
            cust = order.customer
            spending[cust] = spending.get(cust, 0) + order.price
        return max(spending.items(), key=lambda x: x[1])[0]