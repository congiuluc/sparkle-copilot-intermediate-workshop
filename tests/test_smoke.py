from decimal import Decimal

from capacity_orders.app import build_service
from capacity_orders.models import OrderStatus


def test_price_per_gbps_palermo_milano():
    service = build_service()
    assert service.pricing.price_per_gbps("PMO", "MIL") == Decimal("95.0")


def test_create_order_is_draft():
    service = build_service()
    order = service.create_order("CUST-001", "PMO", "MIL", 5, 12)
    assert order.status == OrderStatus.DRAFT


def test_submit_order():
    service = build_service()
    order = service.create_order("CUST-001", "PMO", "MIL", 5, 12)
    service.submit(order.id)
    assert order.status == OrderStatus.SUBMITTED
