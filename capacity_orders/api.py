import json
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .orders import OrderError, OrderNotFound

ORDER_PATH = re.compile(r"^/orders/(?P<id>[A-Za-z0-9-]+)$")
SUBMIT_PATH = re.compile(r"^/orders/(?P<id>[A-Za-z0-9-]+)/submit$")


def make_handler(service):
    class Handler(BaseHTTPRequestHandler):
        def _send(self, status, payload):
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _read_json(self):
            length = int(self.headers.get("Content-Length") or 0)
            return json.loads(self.rfile.read(length) or b"{}")

        def do_GET(self):
            path = self.path.split("?")[0]
            if path == "/orders":
                self._send(200, [o.to_dict() for o in service.repository.list()])
                return
            m = ORDER_PATH.match(path)
            if m:
                try:
                    self._send(200, service.get_order(m["id"]).to_dict())
                except OrderNotFound as exc:
                    self._send(404, {"error": str(exc)})
                return
            self._send(404, {"error": "Not found"})

        def do_POST(self):
            try:
                if self.path == "/orders":
                    data = self._read_json()
                    order = service.create_order(
                        data.get("customer_id"),
                        data.get("a_end", ""),
                        data.get("z_end", ""),
                        data.get("bandwidth_gbps"),
                        data.get("term_months", 12),
                    )
                    self._send(201, order.to_dict())
                    return
                m = SUBMIT_PATH.match(self.path)
                if m:
                    self._send(200, service.submit(m["id"]).to_dict())
                    return
                self._send(404, {"error": "Not found"})
            except OrderNotFound as exc:
                self._send(404, {"error": str(exc)})
            except OrderError as exc:
                self._send(400, {"error": str(exc)})
            except json.JSONDecodeError:
                self._send(400, {"error": "Invalid JSON body"})

    return Handler


def serve(service, host="127.0.0.1", port=8080):
    server = ThreadingHTTPServer((host, port), make_handler(service))
    print(f"Serving capacity orders API on http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
