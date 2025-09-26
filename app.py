from flask import Flask, request, jsonify
from scraper import scrape_jobs
from autopost import post_to_wordpress
import os

app = Flask(__name__)

SECURE_TOKEN = os.getenv("SECURE_TOKEN")
WP_ACCESS_TOKEN = os.getenv("WP_ACCESS_TOKEN")
WP_SITE_URL = os.getenv("WP_SITE_URL")

@app.route("/run", methods=["GET"])
def run_autopost():
    token = request.args.get("token")
    if token != SECURE_TOKEN:
        return jsonify({"error": "Unauthorized"}), 401

    try:
        jobs = scrape_jobs()
        posted = []
        for job in jobs:
            success = post_to_wordpress(job, WP_ACCESS_TOKEN, WP_SITE_URL)
            if success:
                posted.append(job['title'])
        return jsonify({"status": "success", "posted_jobs": posted})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
