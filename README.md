# User Profile Card Generator

A simple Flask web application that accepts user profile information and generates a formatted profile card.

## Features

- User form with name, bio and image URL
- Sends form data to the Flask backend using a POST request
- Server-side validation
- Requires all fields
- Bio limited to 300 characters
- Image URL must use HTTPS
- Returns JSON response from the backend
- Builds the profile card from the server response
- Displays user-entered text safely as text instead of HTML
- Shows clear error messages for invalid input

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript

## Project Structure

```text
UserProfileCard/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## Setup

### 1. Install Python

Make sure Python is installed on your computer.

### 2. Install Flask

Open the terminal inside the project folder and run:

```bash
pip install Flask
```

### 3. Run the application

Run:

```bash
python app.py
```

The application will run at:

```text
http://127.0.0.1:5000
```

Open this address in a web browser.

## How to Use

Enter:

- Name
- Bio
- Image URL starting with `https://`

Then click **Create Profile**.

The application sends the data to the Flask `/profile` endpoint and creates a profile card using the returned server response.

## Validation

The application rejects invalid input with a `400` error.

Examples:

- Missing name
- Missing bio
- Missing image URL
- Bio longer than 300 characters
- Image URL that does not use HTTPS

## Security Test

HTML entered into the bio field is displayed as plain text.

For example:

```text
<b>hi</b>
```

is displayed as:

```text
<b>hi</b>
```

instead of rendering **hi** in bold.

This is achieved by safely inserting the returned user text using JavaScript `textContent`.

## Screenshots

### Valid Submission

The valid submission shows the generated profile card with the user's name, bio and image.

### Invalid Submission

The invalid submission shows a clear validation error when an HTTP image URL is provided instead of an HTTPS URL.

### HTML Safety Test

The HTML safety test shows `<b>hi</b>` as plain text rather than rendering it as HTML.

## Author

Kavinaya