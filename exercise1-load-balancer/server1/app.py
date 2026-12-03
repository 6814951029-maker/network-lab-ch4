from flask import Flask, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    return "I'm Docker Server 1", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9000)