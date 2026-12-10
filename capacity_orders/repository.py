import itertools
import threading


class InMemoryOrderRepository:
    def __init__(self, customers=None):
        self._orders = {}
        self._customers = {c.id: c for c in (customers or [])}
        self._seq = itertools.count(1)
        self._lock = threading.Lock()

    def next_id(self):
        with self._lock:
            return f"ORD-{next(self._seq):04d}"

    def add(self, order):
        with self._lock:
            self._orders[order.id] = order
        return order

    def get(self, order_id):
        return self._orders.get(order_id)

    def list(self, status=None):
        orders = sorted(self._orders.values(), key=lambda o: o.id)
        if status:
            orders = [o for o in orders if o.status.value == status]
        return orders

    def get_customer(self, customer_id):
        return self._customers.get(customer_id)

    def add_customer(self, customer):
        self._customers[customer.id] = customer
