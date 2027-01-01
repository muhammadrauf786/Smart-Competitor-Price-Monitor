"""
Day 035 - Smart Competitor Price Monitor
src/price_analyzer.py

Uses OpenAI to extract and normalize the main product price and stock details.
"""

import os
import sys
import json
import openai
from dotenv import load_dotenv

from .validation import validate_extraction

load_dotenv()

def extract_price_and_stock(web_text: str) -> dict:
    """Sends page text to OpenAI to parse product price and stock status."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    # Simple truncation
    max_chars = 12000
    if len(web_text) > max_chars:
        web_text = web_text[:max_chars] + "\n...[TRUNCATED]"
        
    system_prompt = (
        "You are an eCommerce Pricing Specialist. Read the text from this page and isolate the primary product price.\n"
        "Rules:\n"
        "1. Exclude prices of sponsored, related, or bundled products.\n"
        "2. Normalize the price to a float value (e.g. converting '$1,299.99' or '1299.99 USD' to 1299.99).\n"
        "3. Output a JSON object containing exactly these keys:\n"
        "   'price': float (null if not found)\n"
        "   'currency': string (e.g. 'USD', 'EUR', or null)\n"
        "   'in_stock': boolean"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": web_text}
            ],
            temperature=0.0,
            response_format={"type": "json_object"}
        )
        return validate_extraction(json.loads(response.choices[0].message.content.strip()))
    except Exception as e:
        print(f"⚠️ OpenAI analysis failed: {e}")
        return {"price": None, "currency": None, "in_stock": False}
