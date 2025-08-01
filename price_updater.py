import time
import random
import requests

SUPABASE_URL = "https://incdznwxwxumgtxlrbts.supabase.co"
SUPABASE_ANON_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImluY2R6bnd4d3h1bWd0eGxyYnRzIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTQwNDg1ODIsImV4cCI6MjA2OTYyNDU4Mn0.zGQQcCY3ycUCgnrsl2SgzOQ2vN-CLRkukeXjGHp5AT8"

HEADERS = {
    "apikey": SUPABASE_ANON_KEY,
    "Authorization": f"Bearer {SUPABASE_ANON_KEY}",
    "Content-Type": "application/json",
    "Accept": "application/json",
}

STOCK_TICKERS = [
    "AAPL", "MSFT", "GOOGL", "AMZN", "TSLA",
    "META", "NVDA", "BRK.B", "JPM", "JNJ",
    "V", "WMT", "PG", "DIS", "MA",
    "HD", "BAC", "NFLX", "ADBE", "PYPL",
    "CRM", "INTC", "T", "CSCO", "PFE",
    "XOM", "KO", "PEP", "ABBV", "ORCL",
    "NKE", "MCD", "MRK", "AMGN", "COST",
    "AVGO", "MDT", "CVX", "TXN", "NEE",
    "QCOM", "BMY", "UNH", "LOW", "HON",
]

def get_current_price(ticker):
    url = f"{SUPABASE_URL}/rest/v1/stocks?select=price&ticker=eq.{ticker}"
    try:
        resp = requests.get(url, headers=HEADERS)
        resp.raise_for_status()
        data = resp.json()
        if data:
            return data[0]['price']
        else:
            return None
    except Exception as e:
        print(f"Hiba ár lekérdezésénél {ticker}: {e}")
        return None

def update_price(ticker, new_price):
    url = f"{SUPABASE_URL}/rest/v1/stocks?ticker=eq.{ticker}"
    payload = {"price": new_price}
    try:
        resp = requests.patch(url, headers=HEADERS, json=payload)
        resp.raise_for_status()
        print(f"Frissítve {ticker}: {new_price:.2f}")
    except Exception as e:
        print(f"Hiba ár frissítésnél {ticker}: {e}")

def simulate_price_change(current_price):
    change_percent = random.uniform(-0.03, 0.03)
    new_price = current_price * (1 + change_percent)
    if new_price < 1:
        new_price = 1
    return new_price

def main():
    print("Price updater elindult...")
    while True:
        for ticker in STOCK_TICKERS:
            current_price = get_current_price(ticker)
            if current_price is None:
                print(f"Nincs adat {ticker}-hez, kihagyva")
                continue
            new_price = simulate_price_change(current_price)
            update_price(ticker, new_price)
        time.sleep(8)  # 15 másodpercenként frissítés

if __name__ == "__main__":
    main()