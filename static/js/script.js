document.getElementById("transactionForm").addEventListener("submit", function(event){

    event.preventDefault();

    let transaction = {

        step: Number(document.getElementById("step").value),

        amount: Number(document.getElementById("amount").value),

        oldbalanceOrg: Number(document.getElementById("oldbalanceOrg").value),

        newbalanceOrig: Number(document.getElementById("newbalanceOrig").value),

        oldbalanceDest: Number(document.getElementById("oldbalanceDest").value),

        newbalanceDest: Number(document.getElementById("newbalanceDest").value),

        isFlaggedFraud: Number(document.getElementById("isFlaggedFraud").value),

        type_CASH_OUT: 0,
        type_DEBIT: 0,
        type_PAYMENT: 0,
        type_TRANSFER: 1
    };


    fetch("/predict", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(transaction)

    })

    .then(response => response.json())

    .then(data => {

        document.getElementById("result").innerHTML =
            data.prediction;

    })

    .catch(error => {

        console.log(error);

    });

});