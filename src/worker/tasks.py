from typing import Dict, Any
from src.worker.llm import llm_explain

def process_fraud_alert(transaction: Dict[str, Any], score: float, shap_values: Dict[str, float]) -> Dict[str, Any]:
    """
    Background task to process a fraud alert.
    LLM-only for now.
    """
    explanation = llm_explain(
        prediction=float(score),
        shap_values=shap_values if isinstance(shap_values, dict) else {},
        raw_values=transaction,
        top_k=5,
        model_desc="credit card fraud classifier"
    )

    print("LLM explanation:\n", explanation.get("text"))

    return {
        "ok": True,
        "score": float(score),
        "txn_id": transaction.get("TransactionID"),
        "explanation": explanation,
    }