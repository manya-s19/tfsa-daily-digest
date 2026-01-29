import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # loads .env into environment

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_summary(market_moves, portfolio_moves, news):
    prompt = f"""
You are writing a factual daily market brief for a personal TFSA.

RULES:
- ONLY use the information provided below
- DO NOT invent causes (no Fed, inflation, oil, etc unless explicitly stated)
- If no clear news driver exists, say so explicitly
- Be concise and specific
- No investment advice

MARKET SNAPSHOT:
{market_moves}

PORTFOLIO SNAPSHOT:
{portfolio_moves}

RELATED NEWS HEADLINES:
{news}

Write a "What Happened Today" section with TWO paragraphs:

Paragraph 1 — Broad Market:
- Describe how major indexes moved today using the numbers above
- If moves were small or mixed, say that explicitly

Paragraph 2 — Your Portfolio:
- Explain which holdings contributed most to gains or losses
- Tie movements to news ONLY if relevant headlines exist
- Otherwise say the move was in line with broader market action

Max 120 words total.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content
