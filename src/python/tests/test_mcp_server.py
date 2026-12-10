import json
import subprocess
import sys
from pathlib import Path

SERVER = Path(__file__).resolve().parent.parent / "tools" / "network_mcp_server.py"


def run_session(*messages):
    payload = "".join(json.dumps(m) + "\n" for m in messages)
    proc = subprocess.run(
        [sys.executable, str(SERVER)], input=payload, capture_output=True, text=True, timeout=20
    )
    assert proc.returncode == 0, proc.stderr
    return [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]


INIT = {"jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                   "clientInfo": {"name": "pytest", "version": "0"}}}
INITIALIZED = {"jsonrpc": "2.0", "method": "notifications/initialized"}


def call(msg_id, name, arguments):
    return {"jsonrpc": "2.0", "id": msg_id, "method": "tools/call",
            "params": {"name": name, "arguments": arguments}}


def test_initialize_and_list_tools():
    responses = run_session(INIT, INITIALIZED, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
    assert len(responses) == 2  # la notifica non riceve risposta
    assert responses[0]["result"]["serverInfo"]["name"] == "sparkle-network"
    names = {t["name"] for t in responses[1]["result"]["tools"]}
    assert names == {"list_pops", "get_route", "quote_price"}


def test_list_pops_and_get_route():
    responses = run_session(INIT, call(2, "list_pops", {}), call(3, "get_route", {"a_end": "mrs", "z_end": "pmo"}))
    pops = json.loads(responses[1]["result"]["content"][0]["text"])
    assert "PMO" in {p["code"] for p in pops}
    route = json.loads(responses[2]["result"]["content"][0]["text"])
    assert route["price_per_gbps_month_eur"] == 120.0


def test_quote_price_uses_pricing_service():
    args = {"a_end": "PMO", "z_end": "MRS", "bandwidth_gbps": 1, "term_months": 36}
    responses = run_session(INIT, call(2, "quote_price", args))
    quote = json.loads(responses[1]["result"]["content"][0]["text"])
    assert quote["monthly_price"] == "108.00"
    assert quote["total_contract_value"] == "3888.00"
    assert quote["currency"] == "EUR"


def test_errors():
    responses = run_session(
        INIT,
        call(2, "get_route", {"a_end": "PMO", "z_end": "FRA"}),
        call(3, "does_not_exist", {}),
        {"jsonrpc": "2.0", "id": 4, "method": "resources/list"},
    )
    assert responses[1]["result"]["isError"] is True
    assert responses[2]["error"]["code"] == -32602
    assert responses[3]["error"]["code"] == -32601
