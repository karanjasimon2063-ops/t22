# deriv_over_under_streamlit_app.py

try:
    import streamlit as st
except ImportError:
    st = None
import pandas as pd
import numpy as np
import argparse
import sys

def analyze_digits(data, window=100):
    digits = [int(str(x)[-1]) for x in data[-window:]]
    counts = {d: digits.count(d) for d in range(10)}
    missing = [d for d, c in counts.items() if c == 0]
    suggestion = None
    if missing:
        suggestion = f"Watch for digit {missing[0]} soon."
    return counts, suggestion

def main_cli(args):
    if args.csv:
        df = pd.read_csv(args.csv)
        ticks = df.iloc[:,0].values.tolist()
        counts, suggestion = analyze_digits(ticks, window=args.window)
        print("Digit counts (last {} ticks):".format(args.window))
        print(counts)
        print("Suggestion:", suggestion)
    elif args.test:
        data = list(range(100))
        counts, suggestion = analyze_digits(data, window=50)
        print("Test counts:", counts)
        print("Test suggestion:", suggestion)

def main_streamlit():
    st.title("Deriv Over/Under Signal Analyzer")
    st.write("Tracks digit frequency in tick data.")
    uploaded_file = st.file_uploader("Upload CSV with tick data", type=["csv"])
    window = st.slider("Window size", 10, 200, 100)
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        ticks = df.iloc[:,0].values.tolist()
        counts, suggestion = analyze_digits(ticks, window)
        st.write("Digit counts (last {} ticks):".format(window))
        st.json(counts)
        st.success(suggestion if suggestion else "No strong signal")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", type=str, help="Path to CSV file with tick data")
    parser.add_argument("--window", type=int, default=100, help="Window size for analysis")
    parser.add_argument("--test", action="store_true", help="Run self-test")
    args, unknown = parser.parse_known_args()
    if st is not None and not args.test and not args.csv:
        main_streamlit()
    else:
        main_cli(args)
