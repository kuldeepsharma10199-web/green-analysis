import azure.functions as func
import csv
import json
from pathlib import Path

app = func.FunctionApp()

@app.route(route="climate", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def climate_api(req: func.HttpRequest) -> func.HttpResponse:
    try:
        data_path = Path(__file__).resolve().parents[1] / "data" / "climate_data.csv"

        with open(data_path, "r", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            records = list(reader)

        result = {
            "project": "GreenTech Analytics",
            "platform": "Microsoft Azure Functions",
            "storage": "Local climate dataset",
            "total_records": len(records),
            "sample_data": records[:10]
        }

        return func.HttpResponse(
            json.dumps(result),
            status_code=200,
            mimetype="application/json"
        )

    except Exception as e:
        return func.HttpResponse(
            json.dumps({"error": str(e)}),
            status_code=500,
            mimetype="application/json"
        ) 