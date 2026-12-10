from datetime import datetime, timezone

from .models import (
    ALLOWED_TERMS,
    ALLOWED_TRANSITIONS,
    MAX_BANDWIDTH_GBPS,
    CapacityOrder,
    OrderStatus,
)


class OrderError(Exception):
    pass


class OrderNotFound(OrderError):
    pass


class OrderService:
    def __init__(self, repository, pricing, network):
        self.repository = repository
        self.pricing = pricing
        self.network = network

    def create_order(self, customer_id, a_end, z_end, bandwidth_gbps, term_months=12):
        customer = self.repository.get_customer(customer_id)
        if customer is None:
            raise OrderError(f"Unknown customer: {customer_id}")
        if not customer.active:
            raise OrderError(f"Customer {customer_id} is not active")
        for code in (a_end, z_end):
            if self.network.get_pop(code) is None:
                raise OrderError(f"Unknown PoP: {code}")
        if a_end.upper() == z_end.upper():
            raise OrderError("A-end and Z-end must be different")
        if not isinstance(bandwidth_gbps, int) or not 0 < bandwidth_gbps <= MAX_BANDWIDTH_GBPS:
            raise OrderError(f"Bandwidth must be between 1 and {MAX_BANDWIDTH_GBPS} Gbps")
        if term_months not in ALLOWED_TERMS:
            raise OrderError(f"Term must be one of {ALLOWED_TERMS} months")
        try:
            price = self.pricing.monthly_price(a_end, z_end, bandwidth_gbps, term_months)
        except ValueError as exc:
            raise OrderError(str(exc)) from exc
        order = CapacityOrder(
            id=self.repository.next_id(),
            customer_id=customer_id,
            a_end=a_end.upper(),
            z_end=z_end.upper(),
            bandwidth_gbps=bandwidth_gbps,
            term_months=term_months,
            monthly_price_eur=price,
        )
        self._log(order, "created")
        return self.repository.add(order)

    def get_order(self, order_id):
        order = self.repository.get(order_id)
        if order is None:
            raise OrderNotFound(f"Order {order_id} not found")
        return order

    def submit(self, order_id):
        order = self.get_order(order_id)
        self._transition(order, OrderStatus.SUBMITTED)
        return order

    def approve(self, order_id, approver):
        order = self.get_order(order_id)
        customer = self.repository.get_customer(order.customer_id)
        # il canone mensile non può superare il fido del cliente
        if float(order.monthly_price_eur) > customer.credit_limit_eur:
            raise OrderError("Monthly price exceeds customer credit limit")
        self._transition(order, OrderStatus.APPROVED, note=f"approved by {approver}")
        return order

    def start_provisioning(self, order_id):
        order = self.get_order(order_id)
        self._transition(order, OrderStatus.PROVISIONING)
        return order

    def activate(self, order_id):
        order = self.get_order(order_id)
        self._transition(order, OrderStatus.ACTIVE)
        return order

    def cancel(self, order_id, reason=""):
        order = self.get_order(order_id)
        if order.status == OrderStatus.CANCELLED:
            raise OrderError(f"Order {order_id} is already cancelled")
        order.status = OrderStatus.CANCELLED
        self._log(order, f"cancelled: {reason}" if reason else "cancelled")
        return order

    def _transition(self, order, new_status, note=None):
        if new_status not in ALLOWED_TRANSITIONS[order.status]:
            raise OrderError(f"Cannot move order {order.id} from {order.status.value} to {new_status.value}")
        order.status = new_status
        self._log(order, note or new_status.value.lower())

    def _log(self, order, event):
        order.history.append({"at": datetime.now(timezone.utc).isoformat(), "event": event})
