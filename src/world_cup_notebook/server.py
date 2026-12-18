"""Local HTTP server: 127.0.0.1 only, standard library only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import compute, demo_input
from .web import PAGE
PORT=17860
def handle(method,path,body=b""):
    if method=="GET" and path=="/": return 200,"text/html; charset=utf-8",PAGE.encode()
    if method=="GET" and path=="/api/health":
        return 200,"application/json",json.dumps({"ok":True,"agente":"ara1786","porta":PORT}).encode()
    if method=="GET" and path=="/api/demo":
        return 200,"application/json",json.dumps(compute(demo_input())).encode()
    if method=="POST" and path=="/api/notebook":
        try: data=json.loads(body or b"{}")
        except Exception: return 400,"application/json",b'{"error":"invalid json"}'
        try: return 200,"application/json",json.dumps(compute(data)).encode()
        except (ValueError,KeyError,TypeError) as e:
            return 400,"application/json",json.dumps({"error":str(e)}).encode()
    return 404,"application/json",b'{"error":"not found"}'
class Handler(BaseHTTPRequestHandler):
    def _go(self,method):
        length=int(self.headers.get("Content-Length") or 0)
        code,ctype,payload=handle(method,self.path.split("?")[0],self.rfile.read(length) if length else b"")
        self.send_response(code); self.send_header("Content-Type",ctype)
        self.send_header("Content-Length",str(len(payload))); self.end_headers(); self.wfile.write(payload)
    def do_GET(self): self._go("GET")
    def do_POST(self): self._go("POST")
    def log_message(self,*a): pass
def serve(port=PORT):
    print(f"ARA 1786 World Cup Notebook at http://127.0.0.1:{port}/ (Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1",port),Handler).serve_forever()
