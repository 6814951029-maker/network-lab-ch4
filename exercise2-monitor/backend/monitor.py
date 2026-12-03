from flask import Flask, jsonify
import json
import os
import socket

app = Flask(__name__)

def check_server(host, port):
    """ตรวจสอบสถานะเซิร์ฟเวอร์โดยการพยายามเชื่อมต่อ"""
    try:
        with socket.create_connection((host, port), timeout=3):
            return "Online"
    except Exception:
        return "Offline"

@app.route('/status', methods=['GET'])
def status():
    config_path = os.path.join(os.getcwd(), "config", "servers.json")
    with open(config_path, 'r') as file:
        servers = json.load(file)

    status = {server["name"]: check_server(server["host"], server["port"]) for server in servers}
    return jsonify(status)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9500)