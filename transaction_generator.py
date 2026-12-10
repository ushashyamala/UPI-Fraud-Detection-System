import requests
import random
import time


url = "http://127.0.0.1:8000/predict"


while True:

    # 25% fraud, 75% normal
    make_fraud = random.random() < 0.25


    if make_fraud:

        transaction_type = "TRANSFER"

        data = {

            "step": random.randint(1,10),

            "amount": random.randint(300000,1000000),

            "oldbalanceOrg": random.randint(500000,2000000),

            "newbalanceOrig": 0,

            "oldbalanceDest": random.randint(0,10000),

            "newbalanceDest": random.randint(0,10000),

            "type_CASH_OUT": 0,
            "type_DEBIT": 0,
            "type_PAYMENT": 0,
            "type_TRANSFER": 1
        }


    else:

        transaction_type = random.choice(
            ["CASH_OUT","DEBIT","PAYMENT","TRANSFER"]
        )


        data = {

            "step": random.randint(100,700),

            "amount": random.randint(10000,500000),

            "oldbalanceOrg": random.randint(100000,1000000),

            "newbalanceOrig": 0,

            "oldbalanceDest": 0,

            "newbalanceDest": 0,

            "type_CASH_OUT": 1 if transaction_type=="CASH_OUT" else 0,

            "type_DEBIT": 1 if transaction_type=="DEBIT" else 0,

            "type_PAYMENT": 1 if transaction_type=="PAYMENT" else 0,

            "type_TRANSFER": 1 if transaction_type=="TRANSFER" else 0

        }


    try:

        response = requests.post(
            url,
            json=data,
            timeout=10
        )


        if response.status_code == 200:

            print(response.json())

        else:

            print("Flask Error:", response.status_code)
            print(response.text)


    except requests.exceptions.ConnectionError:

        print("❌ Flask server is not running")


    except Exception as e:

        print("Error:", e)



    # Generate next transaction after 1 minute
    time.sleep(60)