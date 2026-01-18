import pandas as pd


def _cod_base(df: pd.DataFrame) -> pd.DataFrame:
    """
    Base COD dataset with derived failure flag.
    """
    cod_df = df[df["payment_method"] == "COD"].copy()
    cod_df["is_cod_failure"] = cod_df["order_status"] != "DELIVERED"
    return cod_df


def cod_failure_by_pincode(df: pd.DataFrame) -> pd.DataFrame:
    cod_df = _cod_base(df)

    stats = (
        cod_df
        .groupby("pincode")
        .agg(
            total_orders=("order_id", "count"),
            failures=("is_cod_failure", "sum")
        )
        .reset_index()
    )

    stats["failure_rate"] = stats["failures"] / stats["total_orders"]
    return stats


def cod_failure_by_category(df: pd.DataFrame) -> pd.DataFrame:
    cod_df = _cod_base(df)

    stats = (
        cod_df
        .groupby("product_category")
        .agg(
            total_orders=("order_id", "count"),
            failures=("is_cod_failure", "sum")
        )
        .reset_index()
    )

    stats["failure_rate"] = stats["failures"] / stats["total_orders"]
    return stats


def cod_failure_by_value_bucket(df: pd.DataFrame) -> pd.DataFrame:
    cod_df = _cod_base(df)

    stats = (
        cod_df
        .groupby("value_bucket")
        .agg(
            total_orders=("order_id", "count"),
            failures=("is_cod_failure", "sum")
        )
        .reset_index()
    )

    stats["failure_rate"] = stats["failures"] / stats["total_orders"]
    return stats


def cod_failure_baseline(df: pd.DataFrame) -> dict:
    cod_df = _cod_base(df)

    total = len(cod_df)
    failures = cod_df["is_cod_failure"].sum()

    return {
        "total_orders": total,
        "failures": failures,
        "failure_rate": failures / total if total > 0 else 0.0,
    }
