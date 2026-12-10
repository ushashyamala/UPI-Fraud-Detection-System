from flask import Flask, render_template, request, jsonify
from datetime import datetime
from zoneinfo import ZoneInfo
import mysql.connector
import joblib
import os
import uuid
import os
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)


# -----------------------------
# Load Model
# -----------------------------
MODEL_PATH = os.path.join("model", "fraud_model.pkl")
model = joblib.load(MODEL_PATH)

print("✅ Random Forest model loaded successfully!")


# -----------------------------
# MySQL Connection Function
# -----------------------------
def get_db_connection():

    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


print("✅ MySQL connection function ready!")


# -----------------------------
# Dashboard
# -----------------------------
@app.route("/")
def dashboard():

    db = get_db_connection()
    cursor = db.cursor(buffered=True)

    cursor.execute("SELECT COUNT(*) FROM transactions")
    total_transactions = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(*) FROM transactions
    WHERE prediction='Fraud Transaction'
    """)
    total_fraud = cursor.fetchone()[0]


    cursor.execute("""
    SELECT COUNT(*) FROM transactions
    WHERE prediction='Normal Transaction'
    """)
    total_normal = cursor.fetchone()[0]


    cursor.execute("""
    SELECT IFNULL(SUM(amount),0)
    FROM transactions
    """)
    total_amount = cursor.fetchone()[0]


    cursor.execute("""
    SELECT transaction_id,
           amount,
           prediction,
           transaction_time
    FROM transactions
    ORDER BY id DESC
    LIMIT 5
    """)

    recent_transactions = cursor.fetchall()


    cursor.execute("""
    SELECT transaction_id,
           amount,
           transaction_time
    FROM transactions
    WHERE prediction = 'Fraud Transaction'
    ORDER BY id DESC
    LIMIT 1
    """)

    latest = cursor.fetchone()

    latest_fraud = None

    fraud_time = None

    cursor.execute("""
        SELECT transaction_id,
            amount,
            transaction_time
        FROM transactions
        WHERE prediction = 'Fraud Transaction'
        ORDER BY id DESC
        LIMIT 1
    """)

    latest_fraud = cursor.fetchone()

    time_ago = None

    if latest_fraud:
        print("DEBUG - Database fraud time:", latest_fraud[2])
        print("DEBUG - Python current time:", datetime.now(ZoneInfo("Asia/Kolkata")))
        difference = datetime.now(ZoneInfo("Asia/Kolkata")) - latest_fraud[2].replace(tzinfo=ZoneInfo("Asia/Kolkata"))
        total_seconds = max(0, int(difference.total_seconds()))

        if total_seconds < 60:
            time_ago = f"{total_seconds} seconds ago"
        elif total_seconds < 3600:
            minutes = total_seconds // 60
            time_ago = f"{minutes} minute{'s' if minutes != 1 else ''} ago"
        else:
            hours = total_seconds // 3600
            time_ago = f"{hours} hour{'s' if hours != 1 else ''} ago"

    cursor.close()
    db.close()


    return render_template(
    "dashboard.html",
    total_transactions=total_transactions,
    total_fraud=total_fraud,
    total_normal=total_normal,
    total_amount=total_amount,
    recent_transactions=recent_transactions,
    latest_fraud=latest_fraud,
    time_ago=time_ago
    )

# -----------------------------
# Live Transactions Page
# -----------------------------
@app.route("/transactions")
def transactions():

    db = get_db_connection()
    cursor = db.cursor(buffered=True)

    cursor.execute("""
        SELECT transaction_id,
               sender,
               receiver,
               amount,
               transaction_time,
               prediction,
               fraud_probability
        FROM transactions
        ORDER BY id DESC
    """)

    transactions_data = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template(
        "transactions.html",
        transactions=transactions_data
    )

# -----------------------------
# Live Alerts Page
# -----------------------------
@app.route("/alerts")
def alerts():

    db = get_db_connection()
    cursor = db.cursor(buffered=True)


    cursor.execute("""
    SELECT transaction_id,
           sender,
           receiver,
           amount,
           transaction_time,
           fraud_probability
    FROM transactions
    WHERE prediction='Fraud Transaction'
    ORDER BY id DESC
    """)


    fraud_transactions = cursor.fetchall()


    alerts_data = []


    for transaction in fraud_transactions:

        probability = transaction[5]


        if probability >= 80:
            risk = "High Risk"

        elif probability >= 50:
            risk = "Medium Risk"

        else:
            risk = "Low Risk"


        alerts_data.append(
            (
                transaction[0],
                transaction[1],
                transaction[2],
                transaction[3],
                transaction[4],
                probability,
                risk
            )
        )


    cursor.close()
    db.close()


    return render_template(
        "alerts.html",
        fraud_transactions=alerts_data
    )



# -----------------------------
# Manual Transaction
# -----------------------------
@app.route("/manual")
def manual():

    return render_template("manual_transaction.html")



# -----------------------------
# Manual Prediction
# -----------------------------
@app.route("/manual_predict", methods=["POST"])
def manual_predict():

    db = get_db_connection()
    cursor = db.cursor(buffered=True)


    data = request.json


    input_data = [[

        1,

        data["amount"],

        data["oldbalanceOrg"],

        data["newbalanceOrig"],

        data["oldbalanceDest"],

        data["newbalanceDest"],

        1 if data["transaction_type"]=="CASH_OUT" else 0,

        1 if data["transaction_type"]=="DEBIT" else 0,

        1 if data["transaction_type"]=="PAYMENT" else 0,

        1 if data["transaction_type"]=="TRANSFER" else 0

    ]]


    prediction = model.predict(input_data)



    probabilities = model.predict_proba(input_data)[0]

    fraud_probability = round(probabilities[1] * 100, 2)

    if prediction[0] == 1:
        result = "Fraud Transaction"
    else:
        result = "Normal Transaction"



    transaction_id = "MAN" + str(uuid.uuid4())[:8].upper()



    query = """

    INSERT INTO manual_transactions

    (transaction_id,
    sender,
    receiver,
    amount,
    transaction_type,
    prediction,
    fraud_probability)

    VALUES (%s,%s,%s,%s,%s,%s,%s)

    """



    values = (

        transaction_id,

        data["sender"],

        data["receiver"],

        data["amount"],

        data["transaction_type"],

        result,

        fraud_probability

    )


    cursor.execute(query, values)

    db.commit()


    cursor.close()
    db.close()



    return jsonify({

        "prediction": result,

        "transaction_id": transaction_id,

        "fraud_probability": fraud_probability

    })



# -----------------------------
# Manual History
# -----------------------------
@app.route("/manual_history")
def manual_history():

    db = get_db_connection()
    cursor = db.cursor(buffered=True)


    cursor.execute("""

    SELECT transaction_id,

           sender,

           receiver,

           amount,

           transaction_type,

           prediction,

           transaction_time

    FROM manual_transactions

    ORDER BY id DESC

    """)


    records = cursor.fetchall()


    cursor.close()
    db.close()


    return render_template(

        "manual_history.html",

        manual_transactions=records

    )
# -----------------------------
# Prediction API
# -----------------------------
@app.route("/predict", methods=["POST"])
def predict():

    db = get_db_connection()
    cursor = db.cursor(buffered=True)


    try:

        data = request.json


        input_data = [[

            data["step"],

            data["amount"],

            data["oldbalanceOrg"],

            data["newbalanceOrig"],

            data["oldbalanceDest"],

            data["newbalanceDest"],

            data["type_CASH_OUT"],

            data["type_DEBIT"],

            data["type_PAYMENT"],

            data["type_TRANSFER"]

        ]]


        prediction = model.predict(input_data)



        probabilities = model.predict_proba(input_data)[0]

        fraud_probability = round(probabilities[1] * 100, 2)

        if prediction[0] == 1:
            result = "Fraud Transaction"
        else:
            result = "Normal Transaction"



        transaction_id = "TXN" + str(uuid.uuid4())[:8].upper()



        query = """

        INSERT INTO transactions

        (transaction_id,
        sender,
        receiver,
        amount,
        transaction_time,
        prediction,
        fraud_probability)

        VALUES (%s,%s,%s,%s,NOW(),%s,%s)

        """



        values = (

            transaction_id,

            data.get("sender", "User_A"),

            data.get("receiver", "User_B"),

            data["amount"],

            result,

            fraud_probability

        )



        cursor.execute(query, values)

        db.commit()



        return jsonify({

            "prediction": result,

            "transaction_id": transaction_id,

            "fraud_probability": fraud_probability

        })



    except Exception as e:


        print("❌ Prediction Error:", e)


        db.rollback()


        return jsonify({

            "error": str(e)

        }),500



    finally:


        cursor.close()

        db.close()



# -----------------------------
# Run Application
# -----------------------------
if __name__ == "__main__":

    app.run(

        host="127.0.0.1",

        port=8000,

        debug=False

    )