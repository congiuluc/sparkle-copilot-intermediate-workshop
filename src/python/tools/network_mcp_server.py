"""Server MCP minimale (stdio) per la rete Sparkle del lab.

Implementa JSON-RPC 2.0 su stdio, un messaggio JSON per riga, usando solo la
standard library. Metodi gestiti: initialize, notifications/initialized,
ping, tools/list, tools/call. Tool esposti: list_pops, get_route, quote_price.

Uso: python src/python/tools/network_mcp_server.py [--data path/to/network.json]
I log vanno su stderr: stdout è riservato ai messaggi del protocollo.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from capacity_orders.network import DEFAULT_DATA_FILE, Network  # noqa: E402
from capacity_orders.pricing import PricingService  # noqa: E402

SERVER_INFO = {"name": "sparkle-network", "version": "0.1.0"}
DEFAULT_PROTOCOL_VERSION = "2025-06-18"

TOOLS: list[dict[str, Any]] = [
    {
        "name": "list_pops",
        "description": "Elenca i PoP (point of presence) della rete con codice, città e paese.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "get_route",
        "description": "Restituisce la rotta tra due PoP (codici, es. PMO e MRS): prezzo EUR/Gbps/mese e latenza.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "a_end": {"type": "string", "description": "Codice PoP A-end, es. PMO"},
                "z_end": {"type": "string", "description": "Codice PoP Z-end, es. MRS"},
            },
            "required": ["a_end", "z_end"],
        },
    },
    {
        "name": "quote_price",
        "description": (
            "Calcola il canone mensile e il valore totale (EUR) di un circuito tra due PoP "
            "usando il PricingService dell'applicazione."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "a_end": {"type": "string"},
                "z_end": {"type": "string"},
                "bandwidth_gbps": {"type": "integer", "minimum": 1},
                "term_months": {"type": "integer", "enum": [12, 24, 36]},
            },
            "required": ["a_end", "z_end", "bandwidth_gbps", "term_months"],
        },
    },
]


class NetworkTools:
    def __init__(self, network: Network) -> None:
        self.network = network
        self.pricing = PricingService(network)

    def list_pops(self) -> list[dict[str, str]]:
        return [vars(p) for p in self.network.pops.values()]

    def get_route(self, a_end: str, z_end: str) -> dict[str, Any]:
        route = self.network.find_route(a_end, z_end)
        if route is None:
            raise ValueError(f"Nessuna rotta tra {a_end} e {z_end}")
        return route

    def quote_price(self, a_end: str, z_end: str, bandwidth_gbps: int, term_months: int) -> dict[str, Any]:
        monthly = self.pricing.monthly_price(a_end, z_end, int(bandwidth_gbps), int(term_months))
        total = monthly * int(term_months)
        return {
            "a_end": a_end.upper(),
            "z_end": z_end.upper(),
            "bandwidth_gbps": int(bandwidth_gbps),
            "term_months": int(term_months),
            "currency": self.network.currency,
            "monthly_price": str(monthly),
            "total_contract_value": str(total),
        }

    def call(self, name: str, arguments: dict[str, Any]) -> Any:
        if name not in {t["name"] for t in TOOLS}:
            raise KeyError(name)
        return getattr(self, name)(**arguments)


def handle(message: dict[str, Any], tools: NetworkTools) -> dict[str, Any] | None:
    method = message.get("method")
    msg_id = message.get("id")
    if msg_id is None:  # notifica: nessuna risposta
        return None

    def ok(result: dict[str, Any]) -> dict[str, Any]:
        return {"jsonrpc": "2.0", "id": msg_id, "result": result}

    def error(code: int, text: str) -> dict[str, Any]:
        return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": code, "message": text}}

    params = message.get("params") or {}
    if method == "initialize":
        return ok({
            "protocolVersion": params.get("protocolVersion", DEFAULT_PROTOCOL_VERSION),
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": SERVER_INFO,
        })
    if method == "ping":
        return ok({})
    if method == "tools/list":
        return ok({"tools": TOOLS})
    if method == "tools/call":
        name = params.get("name", "")
        try:
            data = tools.call(name, params.get("arguments") or {})
        except KeyError:
            return error(-32602, f"Tool sconosciuto: {name}")
        except (TypeError, ValueError) as exc:
            return ok({"content": [{"type": "text", "text": f"Errore: {exc}"}], "isError": True})
        return ok({"content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False)}], "isError": False})
    return error(-32601, f"Metodo non supportato: {method}")


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    data_file = Path(argv[argv.index("--data") + 1]) if "--data" in argv else DEFAULT_DATA_FILE
    tools = NetworkTools(Network.load(data_file))
    print(f"[sparkle-network] MCP server avviato, dati: {data_file}", file=sys.stderr)
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            response = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
        else:
            response = handle(message, tools)
        if response is not None:
            sys.stdout.write(json.dumps(response, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
