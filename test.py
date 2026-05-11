import pandas as pd
import numpy as np
import yfinance as yf

print("✅ Python works!")
print("✅ NumPy version:", np.__version__)
print("✅ Pandas version:", pd.__version__)

# Download stock data
tcs = yf.download("TCS.NS", period="5d")

print("\nTCS Stock Data:")
print(tcs)