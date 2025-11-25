# Web Server using Python

A small, minimal web server project implemented in Python. Useful for learning HTTP basics, serving static files, and exposing a simple JSON API for development or demos.

## Table of Contents

- [Installation](#installation)  
- [Usage](#usage)  
- [Features](#features)  
- [API](#api)  
- [Project structure](#project-structure)  
- [Contributing](#contributing)  
- [License](#license)  
- [Contact](#contact)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/tanvir-136/web-server-python.git
cd web-server-using-python
```

2. Create and activate a virtual environment (recommended):
```bash
python3 -m venv .venv
source .venv/bin/activate   # macOS / Linux
.venv\Scripts\activate      # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```
If the server uses only the standard library, this step may be unnecessary.

## Usage

Run the server (example assumes `server.py` is the entry point):
```bash
python server.py
```

Default behavior:
- Binds to localhost on port 8000 (or the port defined in `config` or environment variables).
- Serves static files from a `public/` (or `static/`) directory.
- Exposes a small JSON API at `/api`.

Example requests:
```bash
# Health check
curl http://localhost:8000/

# JSON API endpoint
curl http://localhost:8000/api

# POST example (if supported)
curl -X POST -H "Content-Type: application/json" -d '{"key":"value"}' http://localhost:8000/api/data
```

To change host/port, set environment variables or edit the configuration in `server.py`:
# Simple Python Web Server

A small, single-file educational HTTP server implemented in `web_server.py`.
It's intended for learning how HTTP requests and responses work. Do not use this server in production.

## Requirements

- Python 3.8 or newer (uses only the standard library)

## Quick start

1. Open a terminal in the project folder (where `web_server.py` is located).
2. Run:

```bash
python3 web_server.py
```

By default the server binds to `127.0.0.1:8080`. Stop the server with Ctrl+C.

## Available routes

- GET /
    - Home page (HTML)
- GET /about
    - About page (HTML)
- GET /test/info
    - Shows the raw HTTP request headers/body you sent
- GET /test/redirect
    - Responds with a 302 redirect to `/about`
- GET /test/error
    - Intentionally raises an exception to demonstrate a 500 response

Any other path returns a 404 HTML page.

## Examples

Using curl:

```bash
# Home page
curl http://127.0.0.1:8080/

# See request headers/raw data
curl http://127.0.0.1:8080/test/info

# Follow redirect (shows /about content)
curl -L http://127.0.0.1:8080/test/redirect

# Trigger a 500 error (for testing)
curl http://127.0.0.1:8080/test/error
```

## Notes

- This server is multi-threaded: each connection is handled in a separate thread.
- It is educational and not hardened for security or high load.
- If you change the port or host, update the `SimpleWebServer` constructor in `web_server.py` or pass different defaults in the file.

## Files

- `web_server.py` — the server implementation and entry point.
- `LICENSE` — project license (MIT).

## License

This project is provided for learning purposes. See the `LICENSE` file for full terms.