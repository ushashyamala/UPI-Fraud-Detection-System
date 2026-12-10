
import requests
import random
import time

url = "http://127.0.0.1:8000/predict"

# Simulated customer accounts
customers = [
    "CUST1001",
    "CUST1002",
    "CUST1003",
    "CUST1004",
    "CUST1005",
    "CUST1006",
    "CUST1007",
    "CUST1008",
    "CUST1009",
    "CUST1010"
]

while True:

    # Select different sender and receiver accounts
    sender = random.choice(customers)
    receiver = random.choice(customers)

    while receiver == sender:
        receiver = random.choice(customers)

    # 20% chance of fraud-like transaction
    fraud_case = random.randint(1, 5) == 1

    if fraud_case:

        # Fraud-like transaction
        amount = random.randint(10000, 50000)
        old_balance = amount + random.randint(1000, 50000)
        old_dest_balance = random.randint(0, 10000)

        transaction = {
            "sender": sender,
            "receiver": receiver,
            "step": random.randint(1, 700),
            "amount": amount,
            "oldbalanceOrg": old_balance,
            "newbalanceOrig": 0,
            "oldbalanceDest": old_dest_balance,
            "newbalanceDest": old_dest_balance,

            "type_CASH_OUT": 0,
            "type_DEBIT": 0,
            "type_PAYMENT": 0,
            "type_TRANSFER": 1
        }

    else:

        # Normal transaction
        transaction_type = random.choice(
            ["CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]
        )

        amount = random.randint(100, 10000)
        old_balance = random.randint(20000, 100000)
        old_dest_balance = random.randint(10000, 50000)

        transaction = {
            "sender": sender,
            "receiver": receiver,
            "step": random.randint(1, 700),
            "amount": amount,
            "oldbalanceOrg": old_balance,
            "newbalanceOrig": old_balance - amount,
            "oldbalanceDest": old_dest_balance,
            "newbalanceDest": old_dest_balance + amount,

            "type_CASH_OUT": 1 if transaction_type == "CASH_OUT" else 0,
            "type_DEBIT": 1 if transaction_type == "DEBIT" else 0,
            "type_PAYMENT": 1 if transaction_type == "PAYMENT" else 0,
            "type_TRANSFER": 1 if transaction_type == "TRANSFER" else 0
        }

    try:
        response = requests.post(url, json=transaction, timeout=10)

        if response.status_code == 200:
            print({
                "Sender": sender,
                "Receiver": receiver,
                "Amount": amount,
                "Prediction": response.json()
            })
        else:
            print("Flask Error:", response.status_code)
            print(response.text)

    except requests.exceptions.RequestException as e:
        print("Connection Error:", e)

    # Wait 60 seconds before generating the next transaction
    time.sleep(60)
