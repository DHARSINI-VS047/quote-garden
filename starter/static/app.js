// Calls your Flask API and returns { ok, status, data }. It never throws, so one place handles every error.
async function api(method, url, body) {
  const options = { method, headers: {} };
  if (body !== undefined) {
    options.headers["Content-Type"] = "application/json";
    options.body = JSON.stringify(body);
  }
  try {
    const res = await fetch(url, options);
    const data = await res.json().catch(() => null);
    return { ok: res.ok, status: res.status, data };
  } catch (err) {
    return { ok: false, status: 0, data: { error: "Cannot reach the server. Is it running?" } };
  }
}

// Picks a readable message from an error reply such as {"error": "..."} or {"errors": {"name": "..."}}.
function errorText(data) {
  if (data && typeof data.error === "string") return data.error;
  if (data && data.errors && typeof data.errors === "object") return Object.values(data.errors).join(" ");
  return "Something went wrong. Please try again.";
}

// Quote Generator page (starter). Complete every TODO.
const nextButton = document.getElementById("next");
const message = document.getElementById("message");
const historyList = document.getElementById("history");

function showQuote(quote) {
  document.getElementById("quote-text").textContent = quote.text;
  document.getElementById("quote-author").textContent = quote.author;
  document.getElementById("quote").hidden = false;
}

function showHistory(quotes) {
  historyList.replaceChildren();
  for (const quote of quotes) {
    const item = document.createElement("li");
    const quoteText = document.createElement("span");
    quoteText.textContent = `“${quote.text}”`;
    const author = document.createElement("small");
    author.textContent = `— ${quote.author}`;
    item.append(quoteText, author);
    historyList.append(item);
  }
}

async function getQuote() {
  nextButton.disabled = true;
  message.textContent = "";
  const result = await api("GET", "/api/quote");
  if (result.ok && result.data && result.data.quote) {
    showQuote(result.data.quote);
    showHistory(result.data.history || []);
  } else {
    message.textContent = errorText(result.data);
    message.className = "error";
    if (result.data && Array.isArray(result.data.history)) showHistory(result.data.history);
  }
  nextButton.disabled = false;
}

nextButton.addEventListener("click", getQuote);
async function loadHistory() {
  const result = await api("GET", "/api/history");
  if (result.ok && Array.isArray(result.data)) showHistory(result.data);
  else message.textContent = errorText(result.data);
}

loadHistory();
