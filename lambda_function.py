import boto3
import csv
import json
import io

BUCKET_NAME = "greentech-analytics-data-2cf031b5b4183fd6342f228479"
FILE_NAME = "climate_data.csv"

s3 = boto3.client("s3")

def lambda_handler(event, context):
    response = s3.get_object(
        Bucket=BUCKET_NAME,
        Key=FILE_NAME
    )

    content = response["Body"].read().decode("utf-8")
    reader = csv.DictReader(io.StringIO(content))

    records = []
    total = 0

    for row in reader:
        total += 1
        if len(records) < 10:
            row["value"] = float(row["value"])
            records.append(row)

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "project": "GreenTech Analytics",
            "storage": "Amazon S3",
            "records": total,
            "data": records
        })
    }
