from typing import Dict, Any
from src.worker_files.queue_utils import get_queue
from src.worker_files.tasks import process_fraud_alert

def enqueue_fraud_alert(transaction: Dict[str, Any], prediction_score: float, shap_values: Dict[str, float]):
    q = get_queue("fraud-alerts")
    return q.enqueue(process_fraud_alert, transaction, float(prediction_score), shap_values)