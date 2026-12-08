# GreenTech Analytics – API Documentation

## 1. Introduction

This document describes the REST API endpoints developed for the GreenTech Analytics project. The project provides climate and weather information through Python Flask, AWS Lambda with API Gateway, and a locally tested Azure Functions application.

All API responses use JSON format.

## 2. AWS Climate API (Deployed)

**Base URL:**

`https://qxs5wuouz4.execute-api.us-east-1.amazonaws.com`

**Endpoint:** `/climate`

**HTTP Method:** GET

**Full URL:**

`https://qxs5wuouz4.execute-api.us-east-1.amazonaws.com/climate`

**Description:**

Retrieves climate records stored in Amazon S3 through an AWS Lambda function. Amazon API Gateway provides the HTTPS endpoint.

**Processing flow:**

1. Client sends a GET request to API Gateway.
2. API Gateway invokes the `GreenTechClimateAPI` Lambda function.
3. Lambda retrieves the CSV dataset from Amazon S3.
4. The function returns a JSON response.

**Example request:**

```bash
curl https://qxs5wuouz4.execute-api.us-east-1.amazonaws.com/climate
```

**Response fields:**

| Field | Description |
|---|---|
| project | Project name |
| platform | AWS platform information |
| storage | Dataset storage source |
| total_records | Total number of climate records |
| sample_data | Sample climate records |

**Successful response:** HTTP 200

**Dataset size:** 4,641 records.

## 3. Azure Functions API (Local Prototype)

**Base URL:** `http://localhost:7071`

**Endpoint:** `/api/climate`

**HTTP Method:** GET

**Full URL:** `http://localhost:7071/api/climate`

**Description:**

Retrieves climate data from the local CSV dataset using an Azure Functions HTTP trigger.

**Processing flow:**

1. Client sends a GET request to the local Azure Functions endpoint.
2. The HTTP-triggered function reads the climate CSV file.
3. The function processes the records.
4. A JSON response is returned.

**Example request:**

```bash
curl http://localhost:7071/api/climate
```

**Response fields:**

| Field | Description |
|---|---|
| project | Project name |
| platform | Microsoft Azure Functions |
| storage | Local climate dataset |
| total_records | Total number of records |
| sample_data | Sample climate records |

**Successful response:** HTTP 200

**Important:** This Azure Functions API was tested locally. It was not deployed to Azure Cloud because an Azure subscription was unavailable during implementation.

## 4. Flask Climate and Weather APIs (Local Application)

The Flask application runs locally on port `5001`.

**Base URL:** `http://localhost:5001`

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Displays the project home response |
| `/health` | GET | Checks application health |
| `/climate/co2` | GET | Retrieves CO₂ climate data |
| `/climate/temperature` | GET | Retrieves temperature data |
| `/climate/combined` | GET | Retrieves combined climate data |
| `/climate/s3` | GET | Retrieves climate data from S3 |
| `/weather/<city>` | GET | Retrieves current weather for a city |

### Example: Health check

```bash
curl http://localhost:5001/health
```

### Example: CO₂ data

```bash
curl http://localhost:5001/climate/co2
```

### Example: Temperature data

```bash
curl http://localhost:5001/climate/temperature
```

### Example: Combined climate data

```bash
curl http://localhost:5001/climate/combined
```

### Example: S3 climate data

```bash
curl http://localhost:5001/climate/s3
```

## 5. OpenWeatherMap Integration

**Endpoint:** `/weather/<city>`

**Method:** GET

**Example:**

```bash
curl http://localhost:5001/weather/Hyderabad
```

**Description:**

The Flask application retrieves current weather information from the OpenWeatherMap API.

The API key is configured using the `WEATHER_API_KEY` environment variable rather than being stored directly in the source code.

**Example response:**

```json
{
  "city": "Hyderabad",
  "humidity": 40,
  "source": "OpenWeatherMap",
  "temperature": 31.05,
  "weather": "haze"
}
```

Actual weather values change depending on the API response and request time.

## 6. HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | Request successful |
| 400 | Bad request |
| 401 | Unauthorized request |
| 404 | Endpoint not found |
| 500 | Internal server error |
| 503 | Service temporarily unavailable |

## 7. Data Format and Security

- APIs return responses in JSON format.
- AWS API Gateway provides HTTPS for the deployed AWS endpoint.
- AWS Lambda uses IAM permissions to access the S3 dataset.
- S3 public access is blocked and server-side encryption is enabled.
- Weather API credentials are configured through environment variables.
- The Azure Functions prototype uses a local HTTP endpoint and is not publicly deployed.

## 8. Testing

The APIs were tested using:

- cURL commands
- Browser-based API requests
- ApacheBench load testing
- Local Azure Functions testing

The deployed AWS API successfully returned HTTP 200 responses during individual requests and lower-concurrency tests. Some HTTP 503 responses occurred during higher-concurrency testing.

The Azure endpoint was tested locally; therefore, its performance results should not be treated as a direct comparison with the deployed AWS endpoint.

## 9. Project Repository

GitHub: https://github.com/kuldeepsharma10199-web/green-analysis.git

