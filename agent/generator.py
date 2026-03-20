import anthropic
import os
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def generate_sql(question, schema):
    """Generates SQL from a natural language question."""
    
    prompt = f"""
You are an expert SQL analyst. Given the database schema below, write a SQL query to answer the question.

Schema:
{schema}

Question: {question}

Rules:
- Return ONLY the SQL query, nothing else
- No explanations, no markdown, no backticks
- Use only the table and columns in the schema
- Keep the query efficient and correct
"""

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text.strip()