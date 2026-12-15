# Quote Garden — Quote Generator with History

A beginner-friendly Flask app that fetches a random quote from DummyJSON, displays it, and stores the last 10 unique quotes in SQLite. The browser calls only this Flask app; the Flask server calls the external quotes API.

## Features
- Fetches quotes from `https://dummyjson.com/quotes/random` on the Flask backend.
- Uses a 5-second request timeout and handles HTTP, network, timeout, invalid JSON, and missing-field errors.
- Saves quote text, author, and fetch time in SQLite.
- Prevents duplicate quote/author pairs with a database `UNIQUE` constraint and `INSERT OR IGNORE`.
- Displays the latest 10 unique saved quotes and keeps history after restarting the app.
- Shows a friendly error message if the API is unavailable; existing history remains visible.
- Uses `textContent` when displaying API data in the browser.

## Requirements
- Python 3.10 or newer
- Internet connection for the real DummyJSON API

## Run on Windows (PowerShell)
1. Extract this ZIP file.
2. Open the extracted `quote-generator-history` folder in VS Code.
3. Open Terminal → New Terminal.
4. Move into the app folder:
   ```powershell
   cd starter
   ```
5. Create a virtual environment:
   ```powershell
   py -m venv .venv
   ```
6. Install packages:
   ```powershell
   .venv\Scripts\python -m pip install -r requirements.txt
   ```
7. Start the app:
   ```powershell
   .venv\Scripts\python app.py
   ```
8. Open `http://127.0.0.1:5000` in your browser. Click **Find a new quote**.

If `py` is not recognized, use `python` instead. Keep the terminal running while using the website; press Ctrl+C to stop it.

## Run on macOS / Linux
```bash
cd starter
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```
Then open `http://127.0.0.1:5000`.

## Run automated tests
From the `starter` folder, install the requirements and run:
```powershell
.venv\Scripts\python -m unittest -v
```
The tests use mocked API responses and do not require internet. They check timeout configuration, saving, duplicate prevention, and friendly API failure handling.

## Test with the supplied practice API
The project root contains `mock_quotes_api.py`, which can simulate normal responses and failures. Open a second terminal from the project root and run:
```powershell
python mock_quotes_api.py
```
In the app terminal (inside `starter`), set the practice endpoint and start Flask:
```powershell
$env:QUOTES_API = "http://127.0.0.1:5055/quotes/random"
.venv\Scripts\python app.py
```
To test failures, stop the mock server and restart it with one of these options:
```powershell
python mock_quotes_api.py --fail 1
python mock_quotes_api.py --slow 8
python mock_quotes_api.py --repeat
python mock_quotes_api.py --bad-json
```
Restart the Flask terminal after changing `QUOTES_API` or a mock mode. To return to the real API, open a fresh terminal without the `QUOTES_API` variable and run the app normally.

## API details
| Purpose | Method and route | Description |
|---|---|---|
| Web page | `GET /` | Serves the quote generator. |
| New quote | `GET /api/quote` | Fetches from the external API, saves it if unique, returns quote and history. |
| History | `GET /api/history` | Returns up to 10 newest saved quotes. |

External API: [DummyJSON random quote](https://dummyjson.com/docs/quotes). Its response uses `quote` and `author`; the app maps these to `text` and `author`.

## Database
SQLite database: `starter/quotes.db` (created automatically). Table `history` contains `id`, `text`, `author`, and `fetched_at`. The pair `(text, author)` is unique. The database file is local and is intentionally excluded from Git so each installation creates its own history.

## Before submission
- Run the app and take your own screenshot showing a quote and history; add it to this README or save it as `screenshot.png`.
- Run the automated tests and the practice API test plan. Record only results you personally observed.
- Push the complete project to a public GitHub repository and submit its URL.

## Project structure
```text
quote-generator-history/
├── README.md
├── README.txt
├── api_notes.md
├── mock_quotes_api.py
├── no_duplicates.md
├── test_plan.md
├── timeouts_and_errors.md
└── starter/
    ├── app.py
    ├── requirements.txt
    ├── test_app.py
    └── static/
        ├── app.js
        ├── index.html
        └── style.css
```
