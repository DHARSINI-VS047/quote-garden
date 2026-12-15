# Quote Garden — Quote Generator with History

Quote Garden is a responsive full-stack quote generator. Visitors can request a fresh quote, while the Flask backend validates the external API response and stores the latest 10 **unique** quotes in SQLite. The page loads saved history automatically, and friendly error states keep the interface usable when the upstream service is unavailable.

## Built with
- Python 3.10+
- Flask — application server and JSON API
- Requests — server-side quote API calls with a 5-second timeout
- SQLite — persistent history and database-enforced duplicate prevention
- HTML, CSS and vanilla JavaScript — responsive frontend using `fetch()`

## Run it on your computer

Open a terminal in the `starter` folder.

### Windows (PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5000** in your browser. Stop the server with `Ctrl+C`.

## Features
1. Fetches a random quote from DummyJSON through Flask.
2. Maps the API fields `quote` and `author` to the app fields `text` and `author`.
3. Uses a five-second request timeout and checks HTTP status codes.
4. Handles request failures, invalid JSON, and missing/invalid quote fields without crashing.
5. Saves quotes to SQLite and uses a `UNIQUE (text, author)` constraint with `INSERT OR IGNORE` to prevent duplicates.
6. Displays the newest 10 unique quotes, newest first.
7. Keeps history after restarting the Flask server.
8. Loads history when the page opens and displays clear loading/success/error feedback.
9. Uses `textContent` for API-supplied text to avoid injecting HTML into the page.
10. Includes a responsive layout and accessible status messages.

## API routes

| Method | Path | Response / purpose |
|---|---|---|
| GET | `/` | Serves the Quote Garden frontend |
| GET | `/api/quote` | Fetches and validates one quote, saves it if unique, returns `{ "quote": ..., "history": [...] }` |
| GET | `/api/history` | Returns the latest 10 saved unique quotes |

## Project structure
```text
virtualworks-full-stack-development-task-4/
├── README.txt
├── README_template.md
├── README.md
├── api_notes.md
├── mock_quotes_api.py
├── no_duplicates.md
├── test_plan.md
├── timeouts_and_errors.md
└── starter/
    ├── .gitignore
    ├── app.py
    ├── requirements.txt
    └── static/
        ├── app.js
        ├── index.html
        └── style.css
```

## Testing and results

The supplied `mock_quotes_api.py` is included so the required tests can be performed without depending on the live internet API. Start it in one terminal, then start Flask in a second terminal with `QUOTES_API` set to the practice endpoint.

## Screenshot

![Quote Garden application screenshot](screenshot.png)

## Live deployment

Quote Garden is deployed on Render and can be opened here:

**[Open the live Quote Garden website](https://quote-garden-tqeu.onrender.com/)**

The free Render service uses temporary local storage. SQLite history may reset when the service restarts or is redeployed; this deployment is intended as a live demo.

### Start the practice API

From the project root:
```bash
python mock_quotes_api.py
```

In a second terminal, from the `starter` folder:

**Windows PowerShell**
```powershell
$env:QUOTES_API = "http://127.0.0.1:5055/quotes/random"
python app.py
```

**macOS / Linux**
```bash
QUOTES_API=http://127.0.0.1:5055/quotes/random python app.py
```

### Test cases
| # | Test | Expected result | Result |
|---|---|---|---|
| 1 | Click New quote 5 times with normal practice API | Quotes display and history grows, newest first | Ready to run |
| 2 | Start mock API with `--fail 1` | Friendly error; history remains available | Ready to run |
| 3 | Start mock API with `--slow 8` | Request times out after about 5 seconds; page remains responsive | Ready to run |
| 4 | Start mock API with `--repeat` and request 10 times | At most 3 unique quotes appear | Ready to run |
| 5 | Start mock API with `--bad-json` | Friendly error; no crash page | Ready to run |
| 6 | Restart Flask and reload page | Previously saved history is loaded from SQLite | Ready to run |
| 7 | Request 15 quotes | Only the latest 10 unique entries are shown | Ready to run |

**Important:** The test cases are documented and the app is implemented for them, but you should run each case on your own computer and change its result from “Ready to run” to “Passed” only after you observe it. Do not claim a test passed without running it.

## Troubleshooting
- If `python` is not recognized on Windows, try `py`.
- If port 5000 is already in use, run with a different port: `PORT=5001 python app.py` (PowerShell: `$env:PORT="5001"; python app.py`).
- If dependencies are missing, activate the virtual environment and run `python -m pip install -r requirements.txt`.
- If the page opens but quotes fail, check that the practice API or internet connection is available and that `QUOTES_API` points to the correct endpoint.
- If you change the database schema while experimenting, stop Flask and remove `starter/quotes.db` to create a fresh test database. This deletes local test history.

## What I learned
- How a browser frontend communicates with a Flask JSON API using `fetch()`.
- How to call an external API safely from the backend.
- Why request timeouts and HTTP status checks are important.
- How to validate external JSON before using it.
- How SQLite constraints prevent duplicate records reliably.
- How to keep a web page usable when a server-side dependency fails.

## Credits
- Random quote data: [DummyJSON Quotes API](https://dummyjson.com/quotes/random).
- Local practice API and its sample sayings: supplied in this task starter pack.
- Fonts: [DM Sans](https://fonts.google.com/specimen/DM+Sans) and [Playfair Display](https://fonts.google.com/specimen/Playfair+Display) via Google Fonts.
