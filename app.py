from flask import Flask, jsonify, render_template, request
from urllib.parse import urlparse

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # 16 KB JSON request limit
MAX_BIO_LENGTH = 300


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/profile")
def create_profile():
    """Validate profile JSON and return a normalized profile object."""
    if not request.is_json:
        return jsonify(error="Content-Type must be application/json."), 400

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Request body must be a valid JSON object."), 400

    name = data.get("name")
    bio = data.get("bio")
    image_url = data.get("image_url")

    errors = {}
    for field, value in (("name", name), ("bio", bio), ("image_url", image_url)):
        if not isinstance(value, str) or not value.strip():
            errors[field] = f"{field.replace('_', ' ').capitalize()} is required."

    if errors:
        return jsonify(error="Please correct the highlighted fields.", fields=errors), 400

    name = name.strip()
    bio = bio.strip()
    image_url = image_url.strip()

    if len(name) > 80:
        errors["name"] = "Name must be 80 characters or fewer."
    if len(bio) > MAX_BIO_LENGTH:
        errors["bio"] = f"Bio must be {MAX_BIO_LENGTH} characters or fewer."

    parsed = urlparse(image_url)
    if not image_url.startswith("https://") or parsed.scheme != "https" or not parsed.netloc:
        errors["image_url"] = "Image URL must be a valid HTTPS URL."

    if errors:
        return jsonify(error="Please correct the highlighted fields.", fields=errors), 400

    return jsonify(profile={
        "name": name,
        "bio": bio,
        "image_url": image_url
    }), 200


@app.errorhandler(413)
def request_too_large(_error):
    return jsonify(error="Request is too large."), 413


if __name__ == "__main__":
    app.run(debug=True)
