from src.worker_files.queue_utils import get_queue
from src.worker_files.tasks import process_fraud_alert

if __name__ == "__main__":
    q = get_queue("fraud-alerts")
    payload = {"TransactionID": 123456, "TransactionAmt": 250.0}
    score = 0.92
    shap_values = {"TransactionAmt": 0.35, "V12": -0.18, "card1_freq": 0.12}
    job = q.enqueue(process_fraud_alert, payload, score, shap_values)
    print("Enqueued job:", job.id)