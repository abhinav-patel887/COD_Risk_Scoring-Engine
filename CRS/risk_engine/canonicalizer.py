import pandas as pd
import hashlib


def hash_phone(phone: str) -> str:
    return hashlib.sha256(phone.encode()).hexdigest()


def bucket_order_value(value: float) -> str:
    if value < 1000:
        return "LOW (0-999)"
    elif value < 3000:
        return "MID (1000-2999)"
    else:
        return "HIGH (3000+)"


def canonicalize_orders(df: pd.DataFrame) -> pd.DataFrame:
    """
    Converts raw order data into canonical internal representation.
    """

    canon = df.copy()

    # Normalize fields
    canon["order_date"] = pd.to_datetime(canon["order_date"])
    canon["order_value"] = canon["order_value"].astype(float)
    canon["product_category"] = canon["product_category"].str.title()
    canon["payment_method"] = canon["payment_method"].str.upper()
    canon["order_status"] = canon["order_status"].str.upper()
    canon["customer_phone"] = canon["customer_phone"].astype(str)

    # Derived fields
    canon["value_bucket"] = canon["order_value"].apply(bucket_order_value)
    canon["customer_phone_hash"] = canon["customer_phone"].apply(hash_phone)

    # Drop raw phone (privacy-safe)
    canon = canon.drop(columns=["customer_phone"])

    return canon
