from pydantic import BaseModel


class LoanApplication(BaseModel):

    NAME_CONTRACT_TYPE: str

    CODE_GENDER: str

    FLAG_OWN_CAR: str

    FLAG_OWN_REALTY: str

    CNT_CHILDREN: int

    AMT_INCOME_TOTAL: float

    AMT_CREDIT: float

    AMT_ANNUITY: float  

    AMT_GOODS_PRICE: float

    NAME_INCOME_TYPE: str

    NAME_EDUCATION_TYPE: str

    NAME_FAMILY_STATUS: str

    NAME_HOUSING_TYPE: str

    DAYS_BIRTH: int

    DAYS_EMPLOYED: int

    CNT_FAM_MEMBERS: float