from flask import Flask
import os

app = Flask(__name__)

SERVER_NAME = os.getenv("SERVER_NAME", "Unknown")

@app.route("/")
def home():
    return {
        "message": "Welcome to Load Balancer Project",
        "server": SERVER_NAME
    }

@app.route("/health")
def health():
    return {
        "status": "healthy",
        "server": SERVER_NAME
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)