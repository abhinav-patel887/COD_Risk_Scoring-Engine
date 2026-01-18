import pandas as pd


def _delivered_base(df: pd.DataFrame) -> pd.DataFrame:
    """
    Base dataset for post-delivery analysis.
    """
    return df[df["order_status"] == "DELIVERED"].copy()


def return_rate_by_category(df: pd.DataFrame) -> pd.DataFrame:
    delivered = _delivered_base(df)

    stats = (
        delivered
        .groupby("product_category")
        .agg(
            delivered_orders=("order_id", "count"),
            returns=("is_returned", "sum")
        )
        .reset_index()
    )

    stats["return_rate"] = stats["returns"] / stats["delivered_orders"]
    return stats


def return_rate_by_value_bucket(df: pd.DataFrame) -> pd.DataFrame:
    delivered = _delivered_base(df)

    stats = (
        delivered
        .groupby("value_bucket")
        .agg(
            delivered_orders=("order_id", "count"),
            returns=("is_returned", "sum")
        )
        .reset_index()
    )

    stats["return_rate"] = stats["returns"] / stats["delivered_orders"]
    return stats
