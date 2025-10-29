from typing import Dict, Any, List, Tuple, Optional
import json
import re
from openai import OpenAI

# Temporary hardcoded config (replace with settings/env later)
_LLM_API_KEY = "***REMOVED***"
_LLM_MODEL = "openai/gpt-oss-20b"
_LLM_BASE_URL = "https://api.groq.com/openai/v1"  # optional; set to None if not needed

_client = OpenAI(api_key=_LLM_API_KEY, base_url=_LLM_BASE_URL)

def _top_k_from_shap_dict(shap_values: Dict[str, float], k: int) -> List[Tuple[str, float]]:
    try:
        return sorted(shap_values.items(), key=lambda kv: abs(kv[1]), reverse=True)[:k]
    except Exception:
        return []

def _build_prompt(prediction: float,
                  shap_values_dict: Dict[str, float],
                  raw_values: Optional[Dict[str, Any]] = None,
                  top_k: int = 5,
                  model_desc: str = "credit card fraud classifier") -> str:
    """
    Compatible prompt format with previous implementation, but works with a SHAP dict.
    """
    tops = _top_k_from_shap_dict(shap_values_dict, top_k)
    lines = [
        f"Model: {model_desc}",
        f"Predicted probability (or score): {prediction}",
        "Top feature contributions (feature | shap_value | raw_value if present):"
    ]
    for fname, sval in tops:
        rval = f"{raw_values.get(fname)}" if raw_values and fname in raw_values else "N/A"
        direction = "increases" if sval > 0 else "decreases"
        lines.append(f"- {fname} | {sval:.6f} | {rval} -> {direction} risk")

    lines.append(
        "Task: In plain, concise language (3-5 sentences) explain why the model predicted this value. "
        "For each listed feature, state whether it increased or decreased the risk, its relative importance, "
        "and give one short actionable recommendation. Return output as JSON with keys: "
        "summary (string) and feature_explanations (list of {feature, direction, importance, suggestion})."
    )
    return "\n".join(lines)

def llm_explain(prediction: float,
                shap_values: Dict[str, float],
                raw_values: Optional[Dict[str, Any]] = None,
                top_k: int = 5,
                model_desc: str = "credit card fraud classifier") -> Dict[str, Any]:
    """
    Keep behavior consistent with earlier working code: same calling shape and response structure.
    Returns dict: {text, parsed, raw}
    """
    prompt = _build_prompt(prediction, shap_values if isinstance(shap_values, dict) else {}, raw_values, top_k, model_desc)

    response = _client.responses.create(
        input=prompt,
        model=_LLM_MODEL,
    )

    # Extract text like before
    try:
        text = getattr(response, "output_text", None) or getattr(response, "text", None) or str(response)
    except Exception:
        text = str(response)

    # Try to parse JSON from text
    parsed = None
    try:
        parsed = json.loads(text)
    except Exception:
        m = re.search(r"\{[\s\S]*\}", text)
        if m:
            try:
                parsed = json.loads(m.group(0))
            except Exception:
                parsed = None

    return {"text": text, "parsed": parsed, "raw": response}