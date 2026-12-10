import requests

url = "http://127.0.0.1:8000/predict"

data = {
    "step": 1,
    "amount": 5000,
    "oldbalanceOrg": 10000,
    "newbalanceOrig": 5000,
    "oldbalanceDest": 0,
    "newbalanceDest": 5000,
    "isFlaggedFraud": 0,
    "type_CASH_OUT": 1,
    "type_DEBIT": 0,
    "type_PAYMENT": 0,
    "type_TRANSFER": 0
}

response = requests.post(url, json=data)

print(response.json())