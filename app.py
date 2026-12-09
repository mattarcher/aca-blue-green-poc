from flask import Flask
import os
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "service": "web",
        "version": os.getenv("VERSION", "Unknown"),
        "hostname": socket.gethostname(),
        "revision_test": True
    }

@app.route("/health")
def health():
    return {
        "status": "ok",
        "version": os.getenv("VERSION", "unknown")
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)