from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from enum import Enum


class OrderStatus(str, Enum):
    DRAFT = "DRAFT"
    SUBMITTED = "SUBMITTED"
    APPROVED = "APPROVED"
    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    CANCELLED = "CANCELLED"


# Workflow dell'ordine: un ordine ACTIVE non può essere cancellato,
# serve un processo di disconnessione separato (fuori scope).
ALLOWED_TRANSITIONS = {
    OrderStatus.DRAFT: {OrderStatus.SUBMITTED, OrderStatus.CANCELLED},
    OrderStatus.SUBMITTED: {OrderStatus.APPROVED, OrderStatus.CANCELLED},
    OrderStatus.APPROVED: {OrderStatus.PROVISIONING, OrderStatus.CANCELLED},
    OrderStatus.PROVISIONING: {OrderStatus.ACTIVE, OrderStatus.CANCELLED},
    OrderStatus.ACTIVE: set(),
    OrderStatus.CANCELLED: set(),
}

ALLOWED_TERMS = (12, 24, 36)
MAX_BANDWIDTH_GBPS = 400


@dataclass
class Customer:
    id: str
    name: str
    country: str
    credit_limit_eur: float
    active: bool = True


@dataclass(frozen=True)
class PoP:
    code: str
    name: str
    city: str
    country: str


@dataclass
class CapacityOrder:
    id: str
    customer_id: str
    a_end: str
    z_end: str
    bandwidth_gbps: int
    term_months: int
    monthly_price_eur: Decimal
    status: OrderStatus = OrderStatus.DRAFT
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    history: list = field(default_factory=list)

    def to_dict(self):
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "a_end": self.a_end,
            "z_end": self.z_end,
            "bandwidth_gbps": self.bandwidth_gbps,
            "term_months": self.term_months,
            "monthly_price_eur": float(self.monthly_price_eur),
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "history": self.history,
        }
