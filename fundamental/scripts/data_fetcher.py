import yfinance as yf
import pandas as pd
import json
import os
from datetime import datetime

def fetch_fundamental_data(ticker):
    stock = yf.Ticker(ticker)
    info = stock.info
    
    # Simpan data mentah ke folder data/
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"data/{ticker}_fundamental_{timestamp}.json"
    
    with open(filename, 'w') as f:
        json.dump(info, f, indent=4)
    
    print(f"Data untuk {ticker} berhasil disimpan di {filename}")
    return info

if __name__ == "__main__":
    # Contoh penggunaan
    ticker = "NVDA"
    data = fetch_fundamental_data(ticker)
