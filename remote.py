import argparse
import re
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from samsungtvws import SamsungTVWS

parser = argparse.ArgumentParser(description='Local Samsung TV browser remote')
parser.add_argument('host', help='TV IP address on the local network')
parser.add_argument('--name', default='Laptop TV Remote', help='Remote pairing name')
parser.add_argument('--token-file', default='.tv-token', help='File used to persist the TV pairing token')
parser.add_argument('--port', type=int, default=38765, help='Local HTTP port')
args = parser.parse_args()

remote = Path(__file__).resolve().with_name('index.html')
tv = SamsungTVWS(host=args.host, port=8002, token_file=args.token_file,
                 name=args.name, timeout=8, key_press_delay=0.1)
state = 'Connecting to Samsung Q7…'

def connect():
    global state
    if not tv.is_alive():
        tv.open()
    state = 'Connected to Samsung Q7'

class RemoteHandler(BaseHTTPRequestHandler):
    def reply(self, body, content_type='text/plain; charset=utf-8', status=200):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.end_headers()
        self.wfile.write(body.encode('utf-8'))

    def do_GET(self):
        if self.path == '/':
            return self.reply(remote.read_text(), 'text/html; charset=utf-8')
        if self.path == '/status':
            return self.reply(state)
        return self.reply('Not found', status=404)

    def do_POST(self):
        global state
        match = re.fullmatch(r'/key/([A-Z0-9]+)', self.path)
        if not match:
            return self.reply('Not found', status=404)
        key = match[1]
        try:
            connect()
            tv.send_key('KEY_' + key)
            return self.reply('Sent ' + key)
        except Exception as err:
            tv.close()
            state = 'TV connection interrupted. Try again.'
            print(err, flush=True)
            return self.reply(state, status=503)

try:
    connect()
except Exception as err:
    print(err, flush=True)
    state = 'TV unavailable. Press any button to retry.'
print(state, flush=True)
print(f'Open http://localhost:{args.port}', flush=True)
HTTPServer(('127.0.0.1', args.port), RemoteHandler).serve_forever()
