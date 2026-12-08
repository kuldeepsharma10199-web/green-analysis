
import boto3
import pandas as pd
from io import BytesIO
from botocore.exceptions import ClientError

BUCKET_NAME = "greentech-analytics-data-2cf031b5b4183fd6342f228479"
FILE_NAME = "climate_data.csv"


def get_s3_client():
    return boto3.client("s3", region_name="us-east-1")


def read_climate_data_from_s3():
    try:
        s3 = get_s3_client()

        response = s3.get_object(
            Bucket=BUCKET_NAME,
            Key=FILE_NAME
        )

        csv_data = response["Body"].read()
        df = pd.read_csv(BytesIO(csv_data))

        return df

    except ClientError as error:
        print("AWS S3 error:", error)
        raise

    except Exception as error:
        print("Error reading climate data:", error)
        raise
