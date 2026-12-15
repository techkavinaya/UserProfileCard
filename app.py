from flask import Flask, request, jsonify, render_template
from urllib.parse import urlparse

app = Flask(__name__)


def is_valid_https_url(url):
    try:
        parsed = urlparse(url)
        return parsed.scheme == "https" and bool(parsed.netloc)
    except Exception:
        return False


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/profile", methods=["POST"])
def create_profile():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "error": "Invalid request. JSON data is required."
        }), 400

    name = str(data.get("name", "")).strip()
    bio = str(data.get("bio", "")).strip()
    image_url = str(data.get("image_url", "")).strip()

    # Required field validation
    if not name:
        return jsonify({
            "error": "Name is required."
        }), 400

    if not bio:
        return jsonify({
            "error": "Bio is required."
        }), 400

    if not image_url:
        return jsonify({
            "error": "Image URL is required."
        }), 400

    # Maximum bio length
    if len(bio) > 300:
        return jsonify({
            "error": "Bio must be 300 characters or less."
        }), 400

    # Image URL must start with HTTPS
    if not is_valid_https_url(image_url):
        return jsonify({
            "error": "Image URL must be a valid HTTPS URL."
        }), 400

    # Return validated data as JSON
    return jsonify({
        "message": "Profile created successfully.",
        "profile": {
            "name": name,
            "bio": bio,
            "image_url": image_url
        }
    }), 200


if __name__ == "__main__":
    app.run(debug=True)