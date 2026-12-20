"""meter_up.py (Massie lesson 10). Run: python3 -m pytest pipeline/tools/test_meter_up.py"""
import http.server, os, sys, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meter_up


class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(401); self.end_headers()
    def log_message(self, *a): pass


def test_up_and_down():
    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    assert meter_up.is_up("http://127.0.0.1:%d" % port)
    srv.shutdown(); srv.server_close()
    assert not meter_up.is_up("http://127.0.0.1:%d" % port, timeout=1)
