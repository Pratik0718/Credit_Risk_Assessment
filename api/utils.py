import pandas as pd


def create_features(df: pd.DataFrame) -> pd.DataFrame:

    df["AGE"] = (-df["DAYS_BIRTH"] / 365).astype(int)

    df["EMPLOYMENT_YEARS"] = (-df["DAYS_EMPLOYED"] / 365)

    df["CREDIT_TO_INCOME_RATIO"] = (
        df["AMT_CREDIT"] /
        df["AMT_INCOME_TOTAL"]
    )

    df["ANNUITY_TO_INCOME_RATIO"] = (
        df["AMT_ANNUITY"] /
        df["AMT_INCOME_TOTAL"]
    )

    df["GOODS_PRICE_RATIO"] = (
        df["AMT_GOODS_PRICE"] /
        df["AMT_CREDIT"]
    )

    df["INCOME_PER_CHILD"] = (
        df["AMT_INCOME_TOTAL"] /
        (df["CNT_CHILDREN"] + 1)
    )

    df["CREDIT_PER_FAMILY_MEMBER"] = (
        df["AMT_CREDIT"] /
        df["CNT_FAM_MEMBERS"]
    )

    df["HAS_CAR"] = (
        df["FLAG_OWN_CAR"] == "Y"
    ).astype(int)

    df["HAS_HOUSE"] = (
        df["FLAG_OWN_REALTY"] == "Y"
    ).astype(int)

    df["IS_SINGLE"] = (
        df["NAME_FAMILY_STATUS"] == "Single / not married"
    ).astype(int)

    return df