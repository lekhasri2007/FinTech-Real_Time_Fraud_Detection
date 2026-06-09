from locust import HttpUser, task, between
import uuid
from datetime import datetime

class FraudEngineUser(HttpUser):
    wait_time = between(0.1, 0.5)

    @task
    def submit_transaction(self):
        payload = {
            "transaction_id": f"tx-{uuid.uuid4()}",
            "user_id": f"u-{uuid.uuid4().hex[:6]}",
            "amount": 1000.0,
            "merchant": "Amazon",
            "timestamp": datetime.utcnow().isoformat(),
            "location": "Mumbai"
        }
        
        self.client.post("/transaction", json=payload)
