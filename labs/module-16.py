# Academy module 16: ML production
# A .NET storefront calling a versioned Python scoring service
# Local HTTP service, no external framework or credentials required.
import json, math, threading, urllib.request
from http.server import BaseHTTPRequestHandler,HTTPServer
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def do_POST(self):
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<2048: raise ValueError('bounded body required')
            payload=json.loads(self.rfile.read(size))
            x=payload['distance']
            if isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or x<0: raise ValueError('distance')
            body=json.dumps({'minutes':2*x+5,'model_version':'toy-linear-v1'}).encode()
            self.send_response(200)
        except (ValueError,KeyError,TypeError):
            body=b'{"error":"invalid input"}';self.send_response(400)
        self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(body)
server=HTTPServer(('127.0.0.1',0),Handler)
thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
try:
    req=urllib.request.Request(f'http://127.0.0.1:{server.server_port}/predict',data=b'{"distance":4}',headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=2) as response: result=json.load(response)
    assert result['minutes']==13
    print(result)
finally:
    server.shutdown();server.server_close();thread.join()
