import os
import uuid
import re

from app.services.llm_service import generate
from app.config import settings


def extract_html(text):

    match = re.search(r"<!DOCTYPE html.*</html>", text, re.DOTALL)

    if match:
        return match.group()

    return text


def build_site(prompt):

    ai_prompt = f"""
You are a senior frontend developer.

Generate a modern responsive website.

Rules:
- Return ONLY HTML
- No explanation
- Start with <!DOCTYPE html>
- Include CSS inside <style>

Prompt:
{prompt}
"""

    result = generate(ai_prompt)

    html = extract_html(result)

    site_id = str(uuid.uuid4())

    folder = f"{settings.GENERATED_FOLDER}/{site_id}"

    os.makedirs(folder, exist_ok=True)

    file_path = f"{folder}/index.html"

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html)

    return site_id