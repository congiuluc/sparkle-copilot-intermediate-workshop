from decimal import ROUND_HALF_UP, Decimal

# Sconti volume: (soglia in Gbps, sconto). Dalla soglia in su si applica lo sconto.
VOLUME_TIERS = [(100, Decimal("0.20")), (10, Decimal("0.10"))]

# Sconti per durata contrattuale (mesi -> sconto)
TERM_DISCOUNTS = {12: 0.0, 24: 0.05, 36: 0.10}


class PricingService:
    def __init__(self, network):
        self.network = network

    def price_per_gbps(self, a_end: str, z_end: str) -> Decimal:
        route = self.network.find_route(a_end, z_end)
        if route is None:
            raise ValueError(f"No route available between {a_end} and {z_end}")
        return Decimal(str(route["price_per_gbps_month_eur"]))

    def volume_discount(self, bandwidth_gbps: int) -> Decimal:
        for threshold, discount in VOLUME_TIERS:
            if bandwidth_gbps > threshold:
                return discount
        return Decimal("0")

    def term_discount(self, term_months):
        return TERM_DISCOUNTS.get(term_months, 0.0)

    def monthly_price(self, a_end: str, z_end: str, bandwidth_gbps: int, term_months: int) -> Decimal:
        price = self.price_per_gbps(a_end, z_end) * bandwidth_gbps
        price = price * (1 - self.volume_discount(bandwidth_gbps))
        price = price * (1 - Decimal(str(self.term_discount(term_months))))
        return price.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    def total_contract_value(self, a_end, z_end, bandwidth_gbps, term_months):
        monthly = float(self.monthly_price(a_end, z_end, bandwidth_gbps, term_months))
        return round(monthly * term_months, 2)
