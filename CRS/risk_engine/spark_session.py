from pyspark.sql import SparkSession


def get_spark_session():
    """
    Creates a local Spark session compatible with Python 3.9.
    This file should NEVER contain business logic.
    """
    spark = (
        SparkSession.builder
        .appName("COD_Risk_Scoring_Engine")
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "4")
        .getOrCreate()
    )
    return spark
