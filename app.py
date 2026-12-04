import os
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    """Return basic service metadata."""
    return jsonify(
        {
            "service": "sample-aws-cicd-app",
            "status": "running",
            "message": "Deployed automatically via AWS CodePipeline!",
            "version": os.getenv("APP_VERSION", "1.0.0"),
        }
    ), 200


@app.route("/health")
def health():
    """Health check endpoint used by the Application Load Balancer."""
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)
