# Save prediction requests and results into PostgreSQL.

from api.database import get_connection


def save_prediction(data: dict, result: dict):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO predictions (
            age,
            income,
            loan_amount,
            credit_score,
            months_employed,
            num_credit_lines,
            interest_rate,
            loan_term,
            dti_ratio,
            education,
            employment_type,
            marital_status,
            has_mortgage,
            has_dependents,
            loan_purpose,
            has_cosigner,
            prediction,
            default_probability
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (
            data["Age"],
            data["Income"],
            data["LoanAmount"],
            data["CreditScore"],
            data["MonthsEmployed"],
            data["NumCreditLines"],
            data["InterestRate"],
            data["LoanTerm"],
            data["DTIRatio"],
            data["Education"],
            data["EmploymentType"],
            data["MaritalStatus"],
            data["HasMortgage"],
            data["HasDependents"],
            data["LoanPurpose"],
            data["HasCoSigner"],
            result["prediction"],
            result["default_probability"]
        )
    )

    conn.commit()
    cursor.close()
    conn.close()