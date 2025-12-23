from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import signal
import sys

# In-memory storage for demo
orders = []

class OrderHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/orders':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(orders).encode())
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path == '/orders':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            order_data = json.loads(post_data.decode())
            order = {'id': len(orders) + 1, **order_data}
            orders.append(order)
            print(f"Order created: {order}")
            self.send_response(201)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(order).encode())
        else:
            self.send_response(404)
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

def signal_handler(sig, frame):
    print('Shutting down Order Service...')
    sys.exit(0)

if __name__ == '__main__':
    signal.signal(signal.SIGINT, signal_handler)
    server = HTTPServer(('localhost', 5000), OrderHandler)
    print('Order Service running on port 5000')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('Server stopped')
        server.shutdown()