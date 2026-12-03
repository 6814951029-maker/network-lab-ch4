from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route('/')
def index():
    try:
        response = requests.get('http://backend:9500/status')
        server_status = response.json()
    except Exception as e:
        server_status = {"error": "Cannot connect to backend"}

    return render_template('index.html', server_status=server_status)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9500)