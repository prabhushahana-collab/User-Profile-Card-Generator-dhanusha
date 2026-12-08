# User Profile Card Generator

A responsive profile-card creator built with **Python Flask**, HTML, CSS, and vanilla JavaScript. The browser sends profile details to a Flask JSON API; the card is rendered from the server response.

## Features

- Full name, bio, and profile image URL form.
- Flask `POST /profile` JSON endpoint.
- Server-side validation for required fields, 80-character name limit, 300-character bio limit, and HTTPS image URLs.
- HTTP 400 JSON error responses with field-specific messages.
- Safe text rendering with `textContent` (no user content is inserted with `innerHTML`).
- Responsive layout, live bio counter, loading state, and clear success/error messages.
- Automated backend tests with pytest.

## Project structure

```text
user-profile-card-generator/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
├── static/
│   ├── css/style.css
│   └── js/script.js
└── tests/
    └── test_app.py
```

## Requirements

- Python 3.9 or newer
- pip

## Setup and run

### Windows (PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5000** in your browser. The development server runs with Flask debug mode enabled; do not use the debug server in production.

## API documentation

### `POST /profile`

Content-Type: `application/json`

Request:

```json
{
  "name": "Alex Morgan",
  "bio": "Designer, curious thinker, and coffee enthusiast.",
  "image_url": "https://example.com/alex.jpg"
}
```

Successful response (`200 OK`):

```json
{
  "profile": {
    "name": "Alex Morgan",
    "bio": "Designer, curious thinker, and coffee enthusiast.",
    "image_url": "https://example.com/alex.jpg"
  }
}
```

Invalid response (`400 Bad Request`):

```json
{
  "error": "Please correct the highlighted fields.",
  "fields": {
    "image_url": "Image URL must be a valid HTTPS URL."
  }
}
```

All three fields are required. Name is limited to 80 characters, bio to 300 characters, and image URL must be a valid HTTPS URL.

## Run automated tests

Install the test dependency and run:

```bash
pip install pytest
pytest -q
```

The tests cover valid submission, missing fields, overlong bio, non-HTTPS image URL, malformed JSON, and HTML-looking bio text.

## Security note

The frontend renders the returned name and bio using DOM `textContent`. For example, a bio containing `<b>hi</b>` is displayed literally rather than interpreted as markup. Backend validation is authoritative; browser-side form attributes are only a convenience.

## Screenshots for submission

Capture screenshots from your own running application so they accurately show your environment:

1. **Valid submission:** enter a name, a bio, and a publicly accessible HTTPS image URL; submit; capture the success message and generated card.
2. **Invalid submission:** submit an HTTP image URL or a bio longer than 300 characters; capture the field error and HTTP 400 response shown by the UI.
3. **HTML safety (recommended):** use `<b>hi</b>` as the bio and capture that it appears literally on the card.

Save the images in a folder named `screenshots/` and add them to your GitHub repository. Do not use a placeholder image as evidence of a real test.

## Publish to GitHub

1. Create a new **public** repository on GitHub, for example `user-profile-card-generator`.
2. Extract this ZIP file.
3. Open a terminal inside the extracted project folder.
4. Run:

```bash
git init
git add .
git commit -m "Build user profile card generator"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/user-profile-card-generator.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Deployment

This Flask app can be deployed to a Python hosting provider that supports Flask (for example Render or Railway). Configure the start command as:

```bash
gunicorn app:app
```

Add `gunicorn` to `requirements.txt` before deploying:

```text
gunicorn>=21.2
```

Set the hosting provider's Python runtime to a supported version. Do not enable Flask debug mode in production.
