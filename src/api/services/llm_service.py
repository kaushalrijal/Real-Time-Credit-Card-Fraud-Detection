import os
import json
import logging
import re
from typing import Dict, List, Optional, Any

from openai import OpenAI

client = OpenAI(
    api_key="***REMOVED***",
    base_url="https://api.groq.com/openai/v1",
)

logger = logging.getLogger(__name__)


def _build_prompt(prediction: float,
                  shap_values: List[float],
                  feature_names: List[str],
                  raw_values: Optional[Dict[str, Any]] = None,
                  top_k: int = 5,
                  model_desc: str = "model") -> str:
    idx = sorted(range(len(shap_values)), key=lambda i: abs(shap_values[i]), reverse=True)[:top_k]
    lines = [
        f"Model: {model_desc}",
        f"Predicted probability (or score): {prediction}",
        "Top feature contributions (feature | shap_value | raw_value if present):"
    ]
    for i in idx:
        fname = feature_names[i] if i < len(feature_names) else f"feature_{i}"
        sval = shap_values[i]
        rval = f"{raw_values.get(fname)}" if raw_values and fname in raw_values else "N/A"
        s_val = (sval > 0)
        direction = "increases" if s_val else "decreases"
        lines.append(f"- {fname} | {sval:.6f} | {rval} -> {direction} risk")
    lines.append(
        "Task: In plain, concise language (3-5 sentences) explain why the model predicted this value. "
        "For each listed feature, state whether it increased or decreased the risk, its relative importance, "
        "and give one short actionable recommendation. Return output as JSON with keys: "
        "summary (string) and feature_explanations (list of {feature, direction, importance, suggestion})."
    )
    return "\n".join(lines)





def explain_with_llm(prediction: float,
                     shap_values: List[float],
                     feature_names: List[str],
                     raw_values: Optional[Dict[str, Any]] = None,
                     top_k: int = 5,
                     model_desc: str = "model",
                     model: Optional[str] = None) -> Dict[str, Any]:
    """
    Build prompt, call Groq/OpenAI-compatible client, return dict with:
      - text: extracted textual output
      - parsed: parsed JSON (if LLM returned JSON)
      - raw: raw response object/dict for debugging
    """

    print("INSIDE DUMMY LLM SERVICE")
    prompt = _build_prompt(prediction, shap_values, 
    feature_names, raw_values, top_k, model_desc)
    logger.info("Built prompt length=%d", len(prompt))

    try:
        response = client.responses.create(
            input=prompt,
            model="openai/gpt-oss-20b",
        )
    except Exception as exc:
        logger.exception("Groq call failed")
        raise

    # try to extract text
    text = ""
    try:
        text = getattr(response, "output_text", None) or getattr(response, "text", None) or str(response)
    except Exception:
        text = str(response)

    # try to parse JSON from text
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