from typing import Dict, Any, List, Tuple, Optional
import json
import re
from openai import OpenAI

from src.config.settings import get_settings


def _get_client() -> OpenAI:
    settings = get_settings().llm
    if settings.api_key is None:
        raise RuntimeError(
            "LLM__API_KEY is not set. Add it to your .env file or environment."
        )
    return OpenAI(
        api_key=settings.api_key.get_secret_value(),
        base_url=settings.base_url,
    )

def _top_k_from_shap_dict(shap_values: Dict[str, float], k: int) -> List[Tuple[str, float]]:
    try:
        return sorted(shap_values.items(), key=lambda kv: abs(kv[1]), reverse=True)[:k]
    except Exception:
        return []

def _build_prompt(
    prediction: float,
    shap_values_dict: Dict[str, float],
    raw_values: Optional[Dict[str, Any]] = None,
    top_k: int = 5,
    model_desc: str = "credit card fraud classifier",
) -> str:
    """
    Prompt for a single-paragraph, technical yet readable LLM explanation.
    Includes actual transaction data to prevent hallucinations.
    """
    tops = sorted(shap_values_dict.items(), key=lambda kv: abs(kv[1]), reverse=True)[:top_k]
    features_descriptions = []
    for fname, sval in tops:
        if fname.lower().startswith("c"):
            h = "merchant category"
        elif fname.lower().startswith("v"):
            h = "transaction context"
        elif fname.lower().startswith("d"):
            h = "transaction timing"
        elif fname.lower() == "transactionamt":
            h = "transaction amount"
        elif fname.lower() in ["devicetype", "deviceinfo", "deviceinfo_clean"]:
            h = "device used"
        elif fname.lower() == "card6":
            h = "credit card type"
        elif fname.lower() in ["p_emaildomain", "r_emaildomain"]:
            h = "email domain"
        else:
            h = fname
        direction = "higher" if sval > 0 else "lower"
        features_descriptions.append(f"{h} was {direction} than usual")

    factors = "; ".join(features_descriptions)

    # Extract actual transaction data
    transaction_data = []
    if raw_values:
        if "TransactionAmt" in raw_values:
            transaction_data.append(f"Transaction Amount: ${raw_values['TransactionAmt']:.2f}")
        if "TransactionID" in raw_values:
            transaction_data.append(f"Transaction ID: {raw_values['TransactionID']}")
        if "TransactionDT" in raw_values:
            transaction_data.append(f"Transaction Date/Time: {raw_values['TransactionDT']}")
        # Add other relevant fields you want to include
        if "card4" in raw_values:
            transaction_data.append(f"Card Type: {raw_values['card4']}")
        if "addr1" in raw_values or "addr2" in raw_values:
            location = f"{raw_values.get('addr1', '')}, {raw_values.get('addr2', '')}".strip(", ")
            if location:
                transaction_data.append(f"Location: {location}")

    transaction_info = "\n".join(transaction_data) if transaction_data else "Transaction details not available"

    return (f"""
        You are an AI financial assistant. Generate a single concise paragraph explaining why this transaction was flagged as potentially fraudulent. Do not use bullet points, tables, or multiple paragraphs. Use only the factual transaction data and feature information provided below. Do not invent or infer anything not explicitly shown.

ACTUAL TRANSACTION DATA:
{transaction_info}

Model risk score: {prediction:.2f}

Feature contributions (SHAP values):
{raw_values}

The SHAP Values are:
{tops}

The SHAP Values should be explained in descending order of the SHAP Values for the features(Feature with highest SHAP Value should be explained first)

In one paragraph, explain the fraud flag by mentioning only the features whose SHAP values are positive. For each positive SHAP feature, explicitly state the feature name, the feature value, and its SHAP value, and describe how that specific feature increased the likelihood of fraud. Also state that the model detected patterns that differ from the account’s usual behavior. End with a brief reminder that the alert is for the customer’s protection. ONE PARAGRAPH ONLY.    
    """
    )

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

    response = _get_client().responses.create(
        input=prompt,
        model=get_settings().llm.model,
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