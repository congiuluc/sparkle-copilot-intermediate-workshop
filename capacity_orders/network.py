import json
from pathlib import Path

from .models import Customer, PoP

DEFAULT_DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "network.json"


class Network:
    def __init__(self, pops, routes, customers, currency="EUR"):
        self.pops = {p.code: p for p in pops}
        self.routes = routes
        self.customers = customers
        self.currency = currency

    @classmethod
    def load(cls, path=DEFAULT_DATA_FILE):
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
        pops = [PoP(**p) for p in raw["pops"]]
        customers = [Customer(**c) for c in raw.get("customers", [])]
        return cls(pops, raw["routes"], customers, raw.get("currency", "EUR"))

    def get_pop(self, code):
        return self.pops.get(code.upper())

    def find_route(self, a_end, z_end):
        a, z = a_end.upper(), z_end.upper()
        for r in self.routes:
            if (r["a_end"], r["z_end"]) in ((a, z), (z, a)):
                return r
        return None
