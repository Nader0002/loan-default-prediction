from fastapi.testclient import TestClient
from unittest.mock import patch

from api.main import app


client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }

def test_predict():

    payload = {
        "Age": 30,
        "Income": 90000,
        "LoanAmount": 12000,
        "CreditScore": 780,
        "MonthsEmployed": 120,
        "NumCreditLines": 6,
        "InterestRate": 4.5,
        "LoanTerm": 36,
        "DTIRatio": 0.18,
        "Education": "Bachelor's",
        "EmploymentType": "Full-time",
        "MaritalStatus": "Married",
        "HasMortgage": "Yes",
        "HasDependents": "Yes",
        "LoanPurpose": "Home",
        "HasCoSigner": "Yes"
    }

    with patch(
        "api.main.predict_default",
        return_value={
            "prediction": 0,
            "default_probability": 0.25
        }
    ), patch(
        "api.main.save_prediction"
    ) as mock_save_prediction:

        response = client.post(
            "/predict",
            json=payload
        )

    assert response.status_code == 200

    data = response.json()

    assert data["prediction"] == 0
    assert data["default_probability"] == 0.25

    mock_save_prediction.assert_called_once()

def test_predict_invalid_age():

    payload = {
        "Age": -5,
        "Income": 90000,
        "LoanAmount": 12000,
        "CreditScore": 780,
        "MonthsEmployed": 120,
        "NumCreditLines": 6,
        "InterestRate": 4.5,
        "LoanTerm": 36,
        "DTIRatio": 0.18,
        "Education": "Bachelor's",
        "EmploymentType": "Full-time",
        "MaritalStatus": "Married",
        "HasMortgage": "Yes",
        "HasDependents": "Yes",
        "LoanPurpose": "Home",
        "HasCoSigner": "Yes"
    }

    response = client.post(
        "/predict",
        json=payload
    )

    assert response.status_code == 422

    data = response.json()


    assert "detail" in data

def test_predict_internal_error():

    payload = {
        "Age": 30,
        "Income": 90000,
        "LoanAmount": 12000,
        "CreditScore": 780,
        "MonthsEmployed": 120,
        "NumCreditLines": 6,
        "InterestRate": 4.5,
        "LoanTerm": 36,
        "DTIRatio": 0.18,
        "Education": "Bachelor's",
        "EmploymentType": "Full-time",
        "MaritalStatus": "Married",
        "HasMortgage": "Yes",
        "HasDependents": "Yes",
        "LoanPurpose": "Home",
        "HasCoSigner": "Yes"
    }

    with patch(
        "api.main.predict_default",
        side_effect=Exception("Model failed")
    ):
        response = client.post(
            "/predict",
            json=payload
        )

    assert response.status_code == 500

    assert response.json() == {
        "detail": "Prediction could not be completed"
    }