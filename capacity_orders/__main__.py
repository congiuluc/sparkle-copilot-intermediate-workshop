import argparse
import json
import sys

from .api import serve
from .app import build_service
from .orders import OrderError


def cmd_pops(service, args):
    for pop in service.network.pops.values():
        print(f"{pop.code:<4} {pop.city:<12} {pop.country}  {pop.name}")


def cmd_quote(service, args):
    pricing = service.pricing
    try:
        monthly = pricing.monthly_price(args.a_end, args.z_end, args.gbps, args.term)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    total = pricing.total_contract_value(args.a_end, args.z_end, args.gbps, args.term)
    print(f"Route {args.a_end.upper()}-{args.z_end.upper()} {args.gbps} Gbps x {args.term} months")
    print(f"  monthly price : {monthly} EUR")
    print(f"  contract total: {total} EUR")
    return 0


def cmd_demo(service, args):
    try:
        o1 = service.create_order("CUST-001", "PMO", "MIL", 10, 24)
        service.submit(o1.id)
        service.create_order("CUST-002", "MRS", "NYC", 100, 36)
    except OrderError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps([o.to_dict() for o in service.repository.list()], indent=2))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="capacity_orders", description="Sparkle capacity orders")
    parser.add_argument("--data", help="path to network.json")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("pops", help="list points of presence")

    q = sub.add_parser("quote", help="price quote for a route")
    q.add_argument("a_end")
    q.add_argument("z_end")
    q.add_argument("--gbps", type=int, required=True)
    q.add_argument("--term", type=int, default=12)

    sub.add_parser("demo", help="create some sample orders and print them")

    s = sub.add_parser("serve", help="start the HTTP API")
    s.add_argument("--host", default="127.0.0.1")
    s.add_argument("--port", type=int, default=8080)

    args = parser.parse_args(argv)
    service = build_service(args.data)
    if args.command == "serve":
        serve(service, args.host, args.port)
        return 0
    handlers = {"pops": cmd_pops, "quote": cmd_quote, "demo": cmd_demo}
    return handlers[args.command](service, args) or 0


if __name__ == "__main__":
    sys.exit(main())
