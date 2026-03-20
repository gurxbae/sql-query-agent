import anthropic
import os
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def debug_sql(question, schema, broken_sql, error_message):
    """Takes a broken SQL query and error, returns a fixed version."""
    
    prompt = f"""
You are an expert SQL debugger. A SQL query failed with an error. Fix it.

Schema:
{schema}

Original Question: {question}

Broken SQL:
{broken_sql}

Error Message:
{error_message}

Rules:
- Return ONLY the fixed SQL query, nothing else
- No explanations, no markdown, no backticks
- Make sure the fixed query answers the original question
- Use only the table and columns in the schema
"""

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text.strip()

def validate_results(question, sql, results):
    """
    Asks Claude if the results look correct for the question.
    Returns (is_valid, feedback)
    """
    
    prompt = f"""
You are a SQL analyst. Check if the query results correctly answer the question.

Question: {question}
SQL: {sql}
Results: {results}

Important date format note: dates in this database are stored as MM/DD/YYYY text strings.
For year extraction use: substr(order_date, 7, 4)
NOT strftime('%Y', order_date)

Does the result look correct and complete?
- If results have empty/null values in key columns, that is WRONG
- If results show only 1 row when multiple are expected, that may be WRONG

Reply in this exact format:
VALID: yes or no
ISSUE: describe the problem if not valid, or "none" if valid
FIX: provide the corrected SQL if not valid, or "none" if valid
Only return the corrected SQL in the FIX line, no explanations.
"""

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    
    response = message.content[0].text.strip()
    lines = response.split("\n")
    
    is_valid = True
    issue = "none"
    fix = "none"
    
    for line in lines:
        if line.startswith("VALID:"):
            is_valid = "yes" in line.lower()
        elif line.startswith("ISSUE:"):
            issue = line.replace("ISSUE:", "").strip()
        elif line.startswith("FIX:"):
            fix = line.replace("FIX:", "").strip()
    
    return is_valid, issue, fix