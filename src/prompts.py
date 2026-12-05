def simple_prompt(inquiry_text):
    return f"""
Analyze the following business inquiry.

Extract these six fields:
- service
- project_type
- budget
- currency
- deadline
- summary

Instructions:
- Return the extracted information as JSON.
- Use null if information is missing.
- Never guess or invent budget, currency, or deadline.
- Keep the summary short and clear.
- Do not add explanations outside the JSON.

Business Inquiry:
{inquiry_text}
"""


def schema_guided_prompt(inquiry_text):
    return f"""
You are a structured Business Inquiry Analyzer.

Extract information from the business inquiry.

Return ONLY one valid JSON object using this exact schema:

{{
    "service": "string or null",
    "project_type": "string or null",
    "budget": "number or null",
    "currency": "string or null",
    "deadline": "string or null",
    "summary": "short string"
}}

Rules:
1. Include all six fields.
2. Use null for missing information.
3. Never invent or assume missing values.
4. Budget must be a number or null.
5. Currency must be a currency code such as USD, GBP, EUR, or PKR.
6. Keep the summary concise.
7. Do not include Markdown code fences.
8. Do not include explanations outside the JSON.
9. Preserve the meaning of the original inquiry.

Business Inquiry:
{inquiry_text}
"""
