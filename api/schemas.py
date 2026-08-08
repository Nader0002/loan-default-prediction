# Define the request schema for loan prediction.

from pydantic import BaseModel, Field


class LoanApplication(BaseModel):
    Age: int = Field(ge=0)
    Income: float = Field(ge=0)
    LoanAmount: float = Field(ge=0)
    CreditScore: int = Field(ge=0)
    MonthsEmployed: int = Field(ge=0)
    NumCreditLines: int = Field(ge=0)
    InterestRate: float = Field(ge=0)
    LoanTerm: int = Field(gt=0)
    DTIRatio: float = Field(ge=0)

    Education: str
    EmploymentType: str
    MaritalStatus: str
    HasMortgage: str
    HasDependents: str
    LoanPurpose: str
    HasCoSigner: str

class PredictionResponse(BaseModel):
    prediction: int
    default_probability: float