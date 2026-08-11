from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import os
from datetime import datetime

# Store events in memory
threat_log = []
blocked_ips = set()
blocked_ports = set()
scan_count = 0

def read_blocked():
    """Read blocked IPs and ports from file"""
    blocked = []
    if os.path.exists("logs/blocked_ips.txt"):
        with open("logs/blocked_ips.txt", "r") as f:
            blocked = f.readlines()
    return blocked

class DashboardHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # Silence server logs

    def do_GET(self):
        if self.path == "/":
            self.serve_dashboard()
        elif self.path == "/data":
            self.serve_data()

    def serve_data(self):
        blocked = read_blocked()
        data = {
            "scan_count": scan_count,
            "threat_log": threat_log[-20:],
            "blocked": [b.strip() for b in blocked],
            "total_blocked_ips": len([b for b in blocked if "BLOCKED" in b]),
            "total_blocked_ports": len([b for b in blocked if "PORT" in b]),
        }
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def serve_dashboard(self):
        html = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Threat Defense Dashboard</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            background: #0a0a0a; 
            color: #00ff88; 
            font-family: 'Courier New', monospace;
            padding: 20px;
        }
        h1 { 
            text-align: center; 
            font-size: 28px;
            color: #00ff88;
            border-bottom: 1px solid #00ff88;
            padding-bottom: 15px;
            margin-bottom: 20px;
            text-shadow: 0 0 10px #00ff88;
        }
        .grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin-bottom: 20px;
        }
        .card {
            background: #111;
            border: 1px solid #00ff88;
            border-radius: 8px;
            padding: 20px;
            text-align: center;
        }
        .card h2 { font-size: 14px; color: #888; margin-bottom: 10px; }
        .card .number { font-size: 48px; color: #00ff88; }
        .card.danger .number { color: #ff4444; }
        .card.warning .number { color: #ffaa00; }
        .status {
            background: #111;
            border: 1px solid #00ff88;
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 20px;
        }
        .status h2 { 
            font-size: 16px; 
            margin-bottom: 15px;
            color: #00ff88;
        }
        .log-entry {
            padding: 8px 12px;
            margin: 5px 0;
            border-radius: 4px;
            font-size: 13px;
            border-left: 3px solid #333;
        }
        .log-entry.threat { 
            background: #1a0000; 
            border-left-color: #ff4444;
            color: #ff4444;
        }
        .log-entry.safe { 
            background: #001a0a; 
            border-left-color: #00ff88;
            color: #00ff88;
        }
        .log-entry.handled { 
            background: #1a1a00; 
            border-left-color: #ffaa00;
            color: #ffaa00;
        }
        .blocked-list {
            background: #111;
            border: 1px solid #ff4444;
            border-radius: 8px;
            padding: 20px;
        }
        .blocked-list h2 { 
            color: #ff4444; 
            margin-bottom: 15px;
        }
        .blocked-item {
            padding: 6px 10px;
            background: #1a0000;
            margin: 4px 0;
            border-radius: 4px;
            font-size: 13px;
            color: #ff4444;
        }
        .pulse {
            display: inline-block;
            width: 10px;
            height: 10px;
            background: #00ff88;
            border-radius: 50%;
            margin-right: 8px;
            animation: pulse 1s infinite;
        }
        @keyframes pulse {
            0% { opacity: 1; }
            50% { opacity: 0.3; }
            100% { opacity: 1; }
        }
        .footer {
            text-align: center;
            color: #444;
            font-size: 12px;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <h1>🛡️ AI Threat Defense Dashboard</h1>
    
    <div class="grid">
        <div class="card">
            <h2>TOTAL SCANS</h2>
            <div class="number" id="scans">0</div>
        </div>
        <div class="card danger">
            <h2>IPs BLOCKED</h2>
            <div class="number" id="ips">0</div>
        </div>
        <div class="card warning">
            <h2>PORTS ISOLATED</h2>
            <div class="number" id="ports">0</div>
        </div>
    </div>

    <div class="status">
        <h2><span class="pulse"></span>LIVE THREAT FEED</h2>
        <div id="feed">Waiting for data...</div>
    </div>

    <div class="blocked-list">
        <h2>🚨 BLOCKED ACTIONS LOG</h2>
        <div id="blocked">No blocks yet.</div>
    </div>

    <div class="footer">Auto-refreshing every 2 seconds</div>

    <script>
        async function update() {
            try {
                const res = await fetch('/data');
                const data = await res.json();
                
                document.getElementById('scans').textContent = data.scan_count;
                document.getElementById('ips').textContent = data.total_blocked_ips;
                document.getElementById('ports').textContent = data.total_blocked_ports;
                
                // Update feed
                const feed = document.getElementById('feed');
                if (data.threat_log.length === 0) {
                    feed.innerHTML = '<div class="log-entry safe">No events yet...</div>';
                } else {
                    feed.innerHTML = data.threat_log.reverse().map(entry => {
                        let cls = 'safe';
                        if (entry.includes('THREAT')) cls = 'threat';
                        if (entry.includes('handled')) cls = 'handled';
                        return `<div class="log-entry ${cls}">${entry}</div>`;
                    }).join('');
                }
                
                // Update blocked list
                const blocked = document.getElementById('blocked');
                if (data.blocked.length === 0) {
                    blocked.innerHTML = '<div class="blocked-item">No blocks yet.</div>';
                } else {
                    blocked.innerHTML = data.blocked.map(b => 
                        `<div class="blocked-item">🔴 ${b}</div>`
                    ).join('');
                }
            } catch(e) {
                console.log('Waiting for server...');
            }
        }
        
        update();
        setInterval(update, 2000);
    </script>
</body>
</html>
        """
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

def start_dashboard():
    server = HTTPServer(("localhost", 8888), DashboardHandler)
    print("🖥️  Dashboard running at http://localhost:8888")
    server.serve_forever()