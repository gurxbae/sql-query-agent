# SQL Query Generator & Debugger Agent

An agentic AI that converts plain-English business questions into SQL queries,
executes them, validates results, and self-debugs errors automatically — 
demonstrating a true agentic plan → act → observe → retry loop.

## What it does
- Accepts plain-English business questions from the user
- Automatically generates SQL queries using Claude AI
- Executes queries against a real SQLite database (9,800 rows)
- Validates results for correctness — not just syntax
- Self-debugs and retries up to 3 times if results are wrong
- Returns clean formatted results

## Tech Stack
Python, Anthropic Claude API, SQLite, pandas, tabulate, python-dotenv

## How to run
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Add your Anthropic API key to `.env` as `ANTHROPIC_KEY=your_key`
4. Add your sales CSV to the project folder
5. Run: `python main.py`

## Example of Self-Debugging in Action
**Question:** "What is the year wise revenue trend?"
- Attempt 1: Generated `strftime('%Y', order_date)` → validation failed (wrong date format)
- Debugger: Automatically fixed to `substr(order_date, 7, 4)`
- Attempt 2: Returned correct year-wise results ✅

## Sample Output
| Year | Total Revenue |
|------|--------------|
| 2015 | $479,856 |
| 2016 | $459,436 |
| 2017 | $600,193 |
| 2018 | $722,052 |