from flask import Flask, render_template, request
import json
from pathlib import Path

#path to downloded SEC ticker file
#Source: https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data
directory_path = Path(__file__).parent / "data" / "company_tickers.json"

#read SEC ticker file into python library
with directory_path.open(encoding="utf-8") as file:
    sec_directory = json.load(file)

#map SEC tickers to company name
COMPANIES = {
    company["ticker"]: company["title"]
    for company in sec_directory.values()
}


def create_app(test_config=None):
    app = Flask(__name__)

    if test_config is not None:
        app.config.from_mapping(test_config)

    @app.get("/")
    def home():
        query = request.args.get("q", "").strip()
        results = []

        if query:
            search_term = query.casefold()

            for ticker, name in COMPANIES.items():
                if search_term in ticker.casefold() or search_term in name.casefold():
                    results.append((ticker, name))

        return render_template("home.html", query=query, results=results)

    return app