import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import guide, demo
from .web import PAGE
PORT=11460
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def _json(self,code,obj):
        b=json.dumps(obj,ensure_ascii=False).encode()
        self.send_response(code); self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path=="/":
            b=PAGE.encode(); self.send_response(200)
            self.send_header("Content-Type","text/html; charset=utf-8")
            self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
        elif self.path=="/api/health": self._json(200,{"ok":True,"agente":"ara1146","porta":PORT})
        elif self.path=="/api/demo": self._json(200,demo())
        else: self._json(404,{"ok":False,"error":"not found"})
    def do_POST(self):
        if self.path!="/api/guide": return self._json(404,{"ok":False,"error":"not found"})
        try:
            d=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
            self._json(200,guide(d.get("topic","bleeding_gums"),d.get("lang","en"),d.get("audience","adult"),d.get("concerns")))
        except Exception as e: self._json(400,{"ok":False,"error":str(e)})
def serve():
    print(f"ARA 1146 at http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1",PORT),H).serve_forever()
