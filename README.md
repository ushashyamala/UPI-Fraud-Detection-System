# UPI Fraud Detection System Using Machine Learning

An intelligent, machine-learning-based web application that identifies potentially fraudulent UPI-like transactions using a Random Forest classifier. The system combines transaction data preprocessing, fraud prediction, Flask web development, MySQL database integration, and a monitoring dashboard to demonstrate how machine learning can support digital payment fraud detection.

<p align="center">
  <strong>Machine Learning | Random Forest | Python | Flask | MySQL</strong>
</p>

---

## 📌 Project Overview

Digital payment platforms have made financial transactions faster and more convenient. However, the increasing use of digital payments also creates opportunities for fraudulent activities.

The **UPI Fraud Detection System** aims to identify potentially suspicious transactions by analyzing transaction-related features using a supervised machine learning model.

The project uses the **PaySim synthetic mobile-money transaction dataset** to train and evaluate a Random Forest classifier. The trained model is integrated into a Flask web application, where transactions can be analyzed individually or monitored through automatically generated transactions.

The system stores transaction predictions and fraud probabilities in a MySQL database and displays the results through a web-based dashboard.

## 🎯 Project Objectives

- Develop a machine learning model to classify transactions as normal or potentially fraudulent.
- Analyze transaction characteristics such as amount, transaction type, and account balance changes.
- Apply data preprocessing and feature encoding techniques.
- Integrate the trained Random Forest model with a Flask application.
- Store transaction information and prediction results in MySQL.
- Provide separate modules for manual transaction analysis and generated transaction monitoring.
- Display transaction statistics and potential fraud alerts through a dashboard.

## ✨ Key Features

### 1. Machine Learning-Based Fraud Detection
- Uses a trained Random Forest Classifier.
- Analyzes transaction features to identify suspicious patterns.
- Produces a classification: **Fraud Transaction** or **Normal Transaction**.
- Calculates a fraud probability score using model prediction probabilities.

### 2. Live Transaction Monitoring Using Generated Transactions
- Generates sample transactions automatically.
- Uses different simulated customer identifiers.
- Sends generated transactions to the Flask prediction endpoint.
- Displays prediction results and stores them in MySQL.
- Provides a demonstration of continuous transaction monitoring.

> This module uses simulated transactions. It is not directly connected to a live bank, UPI application, or payment gateway.

### 3. Manual Transaction Analysis
- Allows users to enter transaction details through a separate interface.
- Processes the entered information using the trained machine learning model.
- Displays the predicted transaction category and fraud probability.
- Helps test individual transactions without relying on the transaction generator.

### 4. Fraud Alerts
- Displays transactions classified as potentially fraudulent.
- Provides access to suspicious transaction details.
- Helps users identify flagged transactions through the application.

### 5. Transaction History
- Maintains recorded transaction information in MySQL.
- Displays previously analyzed transactions.
- Separates manual transaction history from the generated transaction monitoring workflow.

### 6. Interactive Dashboard
- Displays total transaction count.
- Shows normal and potentially fraudulent transaction statistics.
- Displays transaction amount information.
- Highlights recent fraud alerts.
- Provides navigation to the application's different modules.

## 🧠 Machine Learning Approach

### Dataset

**Dataset:** PaySim1 – Synthetic Financial Dataset for Mobile Money

**Source:** [Kaggle – PaySim1 Dataset](https://www.kaggle.com/datasets/ealaxi/paysim1)

PaySim is a synthetic mobile-money transaction dataset designed to simulate financial transaction patterns and fraudulent activities.

The dataset contains transaction information such as:

| Feature | Description |
|---|---|
| `step` | Time step of the transaction |
| `type` | Transaction type |
| `amount` | Transaction amount |
| `nameOrig` | Originating account identifier |
| `oldbalanceOrg` | Originating account balance before transaction |
| `newbalanceOrig` | Originating account balance after transaction |
| `nameDest` | Destination account identifier |
| `oldbalanceDest` | Destination account balance before transaction |
| `newbalanceDest` | Destination account balance after transaction |
| `isFraud` | Target variable indicating fraudulent transactions |

The `isFlaggedFraud` column was excluded from the model input to avoid relying on an existing fraud-flagging indicator that could introduce target leakage.

**Note:** The original dataset is not included in this GitHub repository. It must be downloaded separately.

### Data Preprocessing

The following preprocessing operations are performed:

1. Load the PaySim dataset using Pandas.
2. Separate input features and the target variable.
3. Remove the `isFraud` target and `isFlaggedFraud` columns from the input features.
4. Convert categorical transaction types into numerical features using One-Hot Encoding.
5. Split the dataset into training and testing sets.
6. Use stratified sampling to preserve the class distribution.

### Model Selection – Random Forest Classifier

The project uses the **Random Forest Classifier**, a supervised ensemble learning algorithm.

Random Forest builds multiple decision trees and combines their predictions to produce a final classification.

It was selected because it:
- Handles complex transaction patterns.
- Supports classification problems.
- Can model nonlinear relationships between features.
- Provides prediction probabilities.
- Works with numerical and encoded categorical features.

### Model Configuration

| Parameter | Configuration |
|---|---|
| Algorithm | Random Forest Classifier |
| Number of estimators | 100 |
| Class weight | Balanced |
| Random state | 42 |
| Test size | 20% |
| Stratification | Enabled |

The trained model is saved as:

`model/fraud_model.pkl`

## 📊 Model Performance

The model was evaluated using a held-out test dataset.

**Reported evaluation metrics from the current training run:**

| Metric | Result |
|---|---:|
| Accuracy | 99.97% |
| Precision | 96% |
| Recall | 78% |
| F1-Score | 86% |

### Confusion Matrix

The model produced the following confusion matrix:

| | Predicted Normal | Predicted Fraud |
|---|---:|---:|
| Actual Normal | 209,479 | 8 |
| Actual Fraud | 50 | 178 |

### Understanding the Results

- **Accuracy:** Measures the overall proportion of correct predictions.
- **Precision:** Measures how many transactions predicted as fraud were actually fraudulent.
- **Recall:** Measures how many actual fraudulent transactions were successfully identified.
- **F1-Score:** Balances precision and recall.

Because fraudulent transactions represent a small proportion of the dataset, accuracy alone is not sufficient to evaluate the model. Precision, recall, and F1-score are also important.

The reported recall of 78% indicates that some fraudulent transactions were missed by the model. Improving fraud detection recall while maintaining acceptable precision is an important area for further development.

*These results correspond to the current saved model's reported evaluation run. Performance may differ if the dataset, preprocessing, model configuration, or train/test split changes.*

## 🏗️ System Architecture

```text
              PaySim Dataset
                    |
                    v
          Data Preprocessing
                    |
                    v
          Feature Engineering
                    |
                    v
          Random Forest Model
                    |
                    v
           Trained ML Model
                    |
          ---------------------
          |                   |
          v                   v
    Manual Analysis     Generated Transactions
          |                   |
          v                   v
       Flask Prediction Application
                    |
                    v
           Fraud Classification
                    |
                    v
             MySQL Database
                    |
                    v
            Web Dashboard
          ---------------------
          |         |         |
          v         v         v
      Dashboard  History   Fraud Alerts
```

## 🔄 Application Workflow

1. Transaction information is obtained either through manual entry or the transaction generator.
2. The Flask application receives the transaction data.
3. The application prepares the required model input features.
4. The trained Random Forest model analyzes the transaction.
5. The model predicts whether the transaction is normal or potentially fraudulent.
6. The application calculates the fraud probability.
7. Transaction details and prediction results are stored in MySQL.
8. The dashboard and related pages display the recorded results.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| ML Algorithm | Random Forest Classifier |
| Data Processing | Pandas, NumPy |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | MySQL |
| Database Connectivity | MySQL Connector |
| Model Storage | Pickle |
| Development Environment | Visual Studio Code |
| Version Control | Git and GitHub |

## 📁 Project Structure

```text
UPI-Fraud-Detection-System/
│
├── app.py
│
├── explore_dataset.py
├── find_fraud.py
├── preprocessing.py
├── train_model.py
├── test_prediction.py
│
├── live_transaction_generator.py
├── transaction_generator.py
│
├── model/
│   └── fraud_model.pkl
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── templates/
│   ├── alerts.html
│   ├── dashboard.html
│   ├── manual_history.html
│   ├── manual_transaction.html
│   └── transactions.html
│
├── requirements.txt
├── upi_fraud_detection.sql
└── .gitignore
```

### Important Files

| File | Purpose |
|---|---|
| `app.py` | Main Flask application, prediction routes, and database integration |
| `explore_dataset.py` | Dataset exploration and analysis |
| `find_fraud.py` | Fraud-related data analysis |
| `preprocessing.py` | Data preprocessing operations |
| `train_model.py` | Random Forest model training |
| `test_prediction.py` | Model prediction testing |
| `live_transaction_generator.py` | Generates sample transactions for monitoring |
| `transaction_generator.py` | Additional transaction generation script |
| `fraud_model.pkl` | Saved trained machine learning model |
| `upi_fraud_detection.sql` | Database setup SQL script |
| `requirements.txt` | Python dependency list |

## ⚙️ Installation and Setup

Follow these steps to run the project locally on Windows.

### Prerequisites

Install the following:

- Python
- MySQL Server
- MySQL Workbench
- Visual Studio Code
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/ushashyamala/UPI-Fraud-Detection-System.git
```

### Step 2: Navigate to the Project Directory

```bash
cd UPI-Fraud-Detection-System
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment in PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Download the Dataset

Download the PaySim1 dataset from Kaggle:

https://www.kaggle.com/datasets/ealaxi/paysim1

Place the downloaded CSV file inside the following directory:

```text
dataset/
└── PS_20174392719_1491204439457_log.csv
```

Create the `dataset` folder if it does not exist.

### Step 6: Configure MySQL

1. Start MySQL Server.
2. Open MySQL Workbench.
3. Open the `upi_fraud_detection.sql` file.
4. Execute the SQL script to create the database and required tables.
5. Confirm that the database is named `upi_fraud_detection`.

### Step 7: Configure Environment Variables

Create a `.env` file in the project root directory.

Add your own MySQL connection details:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=upi_fraud_detection
```

Replace `your_mysql_password` with your actual MySQL password.

**Security:** Never commit `.env` to GitHub. It is excluded through `.gitignore`. Do not publish database passwords or other credentials.

### Step 8: Run the Flask Application

```bash
python app.py
```

Open the application in your browser:

http://127.0.0.1:8000

## ▶️ Running Generated Transaction Monitoring

Keep the Flask application running in the first terminal.

Open a second terminal, activate the virtual environment, and run:

```bash
python live_transaction_generator.py
```

The generator sends sample transactions to the Flask application's prediction endpoint:

```text
http://127.0.0.1:8000/predict
```

The application analyzes the generated transactions and records the results in MySQL.

## ✍️ Manual Transaction Analysis

1. Open the Flask application.
2. Navigate to the Manual Transaction Analysis page.
3. Enter the required transaction information.
4. Submit the transaction for analysis.
5. View the model's prediction and fraud probability.
6. Check the manual transaction history for previously analyzed entries.

Manual analysis is a separate testing module and does not represent direct input from a bank or live UPI payment system.

## 🔐 Security and Data Handling

- Database credentials are maintained in environment variables.
- `.env` files are excluded from version control.
- Virtual environments and the original dataset are excluded from GitHub.
- The application uses a local MySQL database for transaction storage.
- The project is intended for educational and demonstration purposes.

## 🚧 Current Limitations

- The project uses the PaySim synthetic mobile-money dataset rather than actual UPI banking transaction records.
- Generated transactions simulate transaction activity and are not received from a real payment gateway.
- The model's performance depends on the dataset and features used during training.
- The current system is a local demonstration and has not been integrated with banking infrastructure.
- A fraud prediction is a model-generated classification, not proof that a transaction is fraudulent.
- The application has not been validated for production financial use.

## 🚀 Future Enhancements

- Improve fraud recall through threshold tuning and model optimization.
- Compare Random Forest with other machine learning algorithms.
- Introduce additional transaction behavior and anomaly-detection features.
- Add user authentication and role-based access.
- Improve dashboard analytics and fraud visualization.
- Integrate secure external transaction APIs where authorized.
- Deploy the application to a cloud environment.
- Add comprehensive testing, logging, and production security controls.

## 🎓 Academic Project

This project was developed as a B.Tech Computer Science and Engineering major project specializing in Cyber Security.

**Project Title:** UPI Fraud Detection Using Machine Learning

**Objective:** To demonstrate how machine learning can be applied to identify potentially fraudulent digital payment transactions through data analysis, classification, and a web-based monitoring system.

## 👩‍💻 Author

**Usha Shyamala**

B.Tech – Computer Science and Engineering  
Specialization: Cyber Security

GitHub: [ushashyamala](https://github.com/ushashyamala)

**Repository:** [UPI Fraud Detection System](https://github.com/ushashyamala/UPI-Fraud-Detection-System)

---

*This project is intended for academic, research, and educational purposes. It is not a certified financial fraud prevention system.*