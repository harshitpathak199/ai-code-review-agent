import json
import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Support local .env + Streamlit Cloud secrets
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    api_key = st.secrets["GROQ_API_KEY"]

client = Groq(api_key=api_key)


def clean_json_response(text):
    """
    Remove markdown wrappers if AI returns JSON inside markdown blocks.
    """
    text = text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "").replace("```", "").strip()

    elif text.startswith("```"):
        text = text.replace("```", "").strip()

    return text


def chunk_code(code, max_chars=6000):
    """
    Reduce code size to avoid Groq free-tier token overflow.
    """
    return code[:max_chars]


def review_code(code):
    """
    Review Python code using Groq LLM.
    """

    prompt = f"""
You are a senior Python code reviewer.

Analyze ONLY the provided Python code.

Strict rules:
- Only report issues actually visible in the code
- Do NOT hallucinate vulnerabilities
- Be conservative with security findings
- Focus on bugs, bad practices, performance issues, and maintainability
- Return ONLY valid JSON
- No explanation outside JSON

Return format:
[
  {{
    "issue": "description",
    "severity": "Low/Medium/High",
    "confidence": integer between 0 and 100,
    "suggestion": "recommended fix"
  }}
]

Python code:
{code}
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.1,
            max_tokens=1200
        )

        result = response.choices[0].message.content
        cleaned = clean_json_response(result)

        parsed = json.loads(cleaned)

        if not isinstance(parsed, list):
            raise Exception("Invalid AI response format.")

        return parsed

    except json.JSONDecodeError:
        raise Exception("AI returned invalid JSON response.")

    except Exception as e:
        raise Exception(f"LLM API Error: {str(e)}")