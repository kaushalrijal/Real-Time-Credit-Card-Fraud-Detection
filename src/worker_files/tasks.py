from typing import Dict, Any
from src.worker_files.llm import llm_explain
from src.worker_files.email_utils import render_fraud_email
from src.worker_files.email_utils import send_email  # new

def process_fraud_alert(transaction: Dict[str, Any], score: float, shap_values: Dict[str, float]) -> Dict[str, Any]:
    explanation = llm_explain(
        prediction=float(score),
        shap_values=shap_values if isinstance(shap_values, dict) else {},
        raw_values=transaction,
        top_k=5,
        model_desc="credit card fraud classifier"
    )

    # Developer visibility
    print("LLM explanation:\n", explanation.get("text"))

    # Attempt email (no-op if disabled)
    subject = f"[ALERT] Fraudulent transaction (score={float(score):.3f})"
    # content = explanation.get("text") or str(explanation)
    html = render_fraud_email(
        transaction=transaction,
        llm_explanation_text=explanation.get("text") or str(explanation)
    )
    recipient = transaction.get("email")  # falls back inside send_email
    email_result = send_email(subject, html, recipient)

    return {
        "ok": True,
        "score": float(score),
        "txn_id": transaction.get("TransactionID"),
        "explanation": explanation,
        "email": email_result,
    }