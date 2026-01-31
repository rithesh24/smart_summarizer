# services/response_parser.py

import json
import re


class ResponseParsingError(Exception):
    """Raised when LLM JSON response cannot be parsed or validated."""
    pass


def parse_llm_response(response_text: str, doc_type: str) -> dict:
    if not response_text or not response_text.strip():
        raise ResponseParsingError("LLM response is empty.")

    try:
        cleaned = response_text.strip()

        # Remove markdown fences if present
        if cleaned.startswith("```"):
            # Remove opening fence
            cleaned = re.sub(r'^```(?:json)?[\s\n]*', '', cleaned)
            # Remove closing fence
            cleaned = re.sub(r'[\s\n]*```$', '', cleaned)
            cleaned = cleaned.strip()

        # Find JSON object boundaries
        start_idx = cleaned.find('{')
        end_idx = cleaned.rfind('}')
        
        if start_idx == -1 or end_idx == -1:
            raise ResponseParsingError("No JSON object found in response")
        
        cleaned = cleaned[start_idx:end_idx + 1]

        # DEBUG: Print what we're trying to parse
        print("=" * 50)
        print("CLEANED JSON TO PARSE:")
        print(cleaned)
        print("=" * 50)

        # Parse JSON
        data = json.loads(cleaned)
        
        # DEBUG: Print parsed data
        print("PARSED DATA:")
        print(json.dumps(data, indent=2))
        print("KEYS:", list(data.keys()))
        print("=" * 50)
        
        # Clean all keys to remove whitespace
        data = _clean_dict_keys(data)
        
        # DEBUG: Print after cleaning
        print("AFTER KEY CLEANING:")
        print("KEYS:", list(data.keys()))
        print("=" * 50)

    except json.JSONDecodeError as e:
        raise ResponseParsingError(f"Invalid JSON from LLM: {str(e)}\n\nReceived:\n{response_text[:500]}")

    doc_type = doc_type.strip().lower()

    if doc_type == "email":
        return _parse_email_json(data)

    if doc_type == "article":
        return _parse_article_json(data)

    raise ResponseParsingError("Unsupported document type.")


def _clean_dict_keys(data):
    """Recursively strip whitespace from all dictionary keys."""
    if isinstance(data, dict):
        return {k.strip(): _clean_dict_keys(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [_clean_dict_keys(item) for item in data]
    else:
        return data


def _parse_email_json(data: dict) -> dict:
    required_keys = ["summary", "key_points", "action_items", "urgency_level"]
    _validate_keys(data, required_keys)

    urgency = data["urgency_level"].capitalize()
    if urgency not in {"Low", "Medium", "High"}:
        urgency = "Low"

    return {
        "summary": data["summary"].strip(),
        "key_points": _clean_list(data["key_points"]),
        "action_items": _clean_list(data["action_items"]),
        "urgency_level": urgency,
    }


def _parse_article_json(data: dict) -> dict:
    required_keys = ["summary", "key_points"]
    _validate_keys(data, required_keys)

    return {
        "summary": data["summary"].strip(),
        "key_points": _clean_list(data["key_points"]),
    }


def _validate_keys(data: dict, keys: list):
    if not isinstance(data, dict):
        raise ResponseParsingError("JSON root must be an object.")

    for key in keys:
        if key not in data:
            available = list(data.keys())
            raise ResponseParsingError(
                f"Missing required key: '{key}'. Available keys: {available}"
            )


def _clean_list(items: list) -> list:
    if not isinstance(items, list):
        return []
    return [item.strip() for item in items if isinstance(item, str) and item.strip()]