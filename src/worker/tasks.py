from typing import Dict, Any

def process_fraud_alert(transaction: Dict[str, Any], score: float, shap_values: Dict[str, float]) -> Dict[str, Any]:
    """
    Background task to process a fraud alert.
    - Later: use LLM to explain SHAP and send email.
    """
    # Minimal behavior for now: return a compact summary so we can validate the worker path.
    # Replace with LLM + email in the next step.
    top_features = sorted(shap_values.items(), key=lambda kv: abs(kv[1]), reverse=True)[:10]
    return {
        "ok": True,
        "score": float(score),
        "top_features": top_features,
        "txn_id": transaction.get("TransactionID"),
    }