from flask import Flask, request, jsonify
from backend_scraper import scrape_facebook

def create_app():
    app = Flask(__name__)

    @app.route('/scrape', methods=['POST'])
    def scrape():
        data = request.get_json()
        url = data.get("url")
        if not url:
            return jsonify({"error": "No URL provided"}), 400
        try:
            result = scrape_facebook(url)
            return jsonify({"data": result})
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    return app

app = create_app()