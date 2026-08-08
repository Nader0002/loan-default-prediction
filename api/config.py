import os

from dotenv import load_dotenv


load_dotenv()


MODEL_PATH = os.path.join(
    "models",
    "loan_default_model.pkl"
)


POSTGRES_HOST = os.getenv("POSTGRES_HOST")
POSTGRES_DB = os.getenv("POSTGRES_DB")
POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")