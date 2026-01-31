# services/prompt_templates.py

EMAIL_PROMPT_TEMPLATE = """
You are a professional business assistant.

Your task is to analyze the following EMAIL content and extract structured insights.

Follow these rules strictly:
- Be concise and factual
- Do not add assumptions
- Do not invent information
- If no action is required, explicitly write "None" under Action Items
- Always determine urgency based on tone, deadlines, and requests

Return ONLY valid JSON in this exact format. Do not include any text before or after the JSON:

{{
  "summary": "2–4 concise sentences",
  "key_points": ["point 1", "point 2"],
  "action_items": ["action 1", "action 2"],
  "urgency_level": "Low | Medium | High"
}}

EMAIL CONTENT:
\"\"\"
{input_text}
\"\"\"
"""


ARTICLE_PROMPT_TEMPLATE = """
You are an expert content analyst.

Summarize the following article.

Rules:
- Focus only on main ideas and key takeaways
- Do not include opinions
- Do not invent facts
- Do NOT include action items or urgency level
- Return ONLY valid JSON
- Do NOT include any text before or after the JSON

Return ONLY valid JSON in this exact format:

{{
  "summary": "2–4 concise sentences",
  "key_points": ["point 1", "point 2"]
}}

ARTICLE TEXT:
\"\"\"
{input_text}
\"\"\"
"""