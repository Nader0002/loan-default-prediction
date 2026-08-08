# Import the required modules for the FastAPI application.

import logging

from fastapi import FastAPI, HTTPException

from api.schemas import LoanApplication, PredictionResponse
from api.model import predict_default
from api.crud import save_prediction
from api.config import LOG_LEVEL


logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Loan Default Prediction API",
    description="Predict whether a customer is likely to default on a loan.",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "name": "Loan Default Prediction API",
        "version": "1.0.0",
        "status": "running",
        "documentation": "/docs"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/predict", response_model=PredictionResponse)
def predict(application: LoanApplication):

    logger.info("Prediction request received")

    try:
        data = application.model_dump()

        result = predict_default(data)

        logger.info(
            "Prediction completed: prediction=%s, probability=%s",
            result["prediction"],
            result["default_probability"]
        )

        save_prediction(data, result)

        logger.info("Prediction saved to database")

        return result

    except HTTPException:
        raise

    except Exception:
        logger.exception("Prediction request failed")

        raise HTTPException(
            status_code=500,
            detail="Prediction could not be completed"
        )