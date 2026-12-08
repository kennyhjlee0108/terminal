# Market Brief

A Korean-language Streamlit prototype that presents a quick market snapshot and explains market moves in plain language.

- Retrieves market data with yfinance
- Presents the current snapshot in a compact dashboard
- Uses Gemini to generate a short Korean explanation of the displayed data

## Run locally

Install the Python dependencies in an isolated environment:

```sh
python -m pip install streamlit yfinance google-generativeai
streamlit run app.py
```

Configure `GEMINI_API_KEY` using Streamlit secrets before running the app. The dashboard is an educational prototype using market data and generated commentary.
