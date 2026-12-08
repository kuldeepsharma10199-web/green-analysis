<<<<<<< HEAD
# GreenTech Analytics – Multi-Cloud Climate Data Integration

## 1. Project Overview

GreenTech Analytics is a cloud-based climate data integration project that collects, processes, stores, and provides access to climate and weather information.

The project demonstrates the use of two cloud platforms:

- **Amazon Web Services (AWS):** Deployed serverless climate API using AWS Lambda, API Gateway, and Amazon S3.
- **Microsoft Azure:** Developed and locally tested an Azure Functions prototype.

The project combines historical climate records with live weather information from the OpenWeatherMap API.

## 2. Project Objectives

- Integrate climate data from multiple sources.
- Build REST APIs that return JSON responses.
- Store climate data securely in cloud storage.
- Implement serverless functions.
- Explore multi-cloud architecture.
- Test API performance under different request loads.

## 3. Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, CSV |
| AWS | Lambda, API Gateway, S3, CloudWatch |
| Azure | Azure Functions, Azure Functions Core Tools |
| Infrastructure as Code | Terraform |
| APIs | REST API, JSON, OpenWeatherMap |
| Testing | ApacheBench, cURL |
| Development | VS Code, Git, GitHub |

## 4. Architecture

### AWS Architecture – Deployed

1. Climate dataset is stored in Amazon S3.
2. AWS Lambda reads the dataset from S3.
3. API Gateway exposes the Lambda function through an HTTPS endpoint.
4. The API returns climate data in JSON format.
5. Lambda execution logs are available through CloudWatch.

### Azure Architecture – Local Prototype

1. An Azure Functions HTTP-triggered function reads the climate CSV dataset.
2. The function processes the records.
3. It returns climate data as a JSON response.

**Note:** The Azure Functions prototype was tested locally because an Azure subscription was not available during implementation. It was not deployed to Azure Cloud.

## 5. Project Structure

```text
greentech-analytics/
│
├── azure-function/
│   ├── function_app.py
│   ├── host.json
│   └── requirements.txt
│
├── data/
│   └── climate_data.csv
│
├── screenshots/
│   └── Deployment and testing evidence
│
├── src/
│   ├── app.py
│   ├── climate.py
│   └── s3_storage.py
│
├── terraform/
│   └── main.tf
│
├── lambda_function.py
├── .gitignore
└── README.md
```

## 6. AWS Deployment Details

**AWS Services:**
- Amazon S3
- AWS Lambda
- Amazon API Gateway
- Amazon CloudWatch

**S3 Bucket:** `greentech-analytics-data-2cf031b5b4183fd6342f228479`

**Lambda Function:** `GreenTechClimateAPI`

**API Endpoint:**

`https://qxs5wuouz4.execute-api.us-east-1.amazonaws.com/climate`

**Method:** GET

The API successfully returned climate data containing 4,641 records from the S3 dataset.

## 7. API Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Project home |
| `/health` | GET | Application health check |
| `/climate/co2` | GET | CO₂ climate data |
| `/climate/temperature` | GET | Temperature data |
| `/climate/combined` | GET | Combined climate data |
| `/climate/s3` | GET | Climate data retrieved from S3 |
| `/weather/<city>` | GET | Current weather information |
| AWS `/climate` | GET | Cloud-hosted climate API |
| Azure `/api/climate` | GET | Locally hosted Azure Functions API |

## 8. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/Komalbaman09/greentech-analytics.git
cd greentech-analytics
```

### Step 2: Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install dependencies

```bash
pip install flask pandas requests boto3
pip install -r azure-function/requirements.txt
```

### Step 4: Configure the weather API key

Get an API key from OpenWeatherMap and configure it as an environment variable:

```bash
export WEATHER_API_KEY='YOUR_API_KEY'
```

Do not commit API keys or credentials to GitHub.

### Step 5: Run the Flask application

```bash
PORT=5001 python3 -m src.app
```

Open:

`http://localhost:5001`

### Step 6: Run the Azure Functions prototype

Open another terminal:

```bash
cd azure-function
func start
```

Open:

`http://localhost:7071/api/climate`

**Note:** Azure Functions Core Tools must be installed to run the local Azure prototype.

## 9. Performance Testing

ApacheBench was used to test API performance.

| Platform / Test | Requests | Concurrency | Successful | Failed |
|---|---:|---:|---:|---:|
| AWS API | 100 | 5 | 100 | 0 |
| AWS API | 200 | 10 | 200 | 0 |
| AWS API | 300 | 20 | 273 | 27 |
| Azure local | 100 | 5 | 100 | 0 |

The AWS API handled the lower-concurrency tests successfully. Some HTTP 503 responses occurred during the higher-concurrency test.

**Testing limitation:** The AWS endpoint was tested in the cloud, while Azure was tested locally. These results are not a direct cloud-to-cloud performance comparison.

## 10. Security Considerations

- S3 public access is blocked.
- Server-side encryption is enabled for the S3 bucket.
- AWS IAM permissions are used to control Lambda access to S3.
- API keys are stored in environment variables.
- Sensitive files and credentials are excluded through `.gitignore`.
- HTTPS is provided by the AWS API Gateway endpoint.

## 11. Limitations and Future Improvements

- Deploy the Azure Functions application to an actual Azure subscription.
- Integrate cloud-to-cloud communication between AWS and Azure.
- Implement OAuth-based authentication.
- Improve API performance under high concurrency.
- Add automated monitoring and alerting.
- Expand climate data sources and visual analytics.

## 12. Conclusion

GreenTech Analytics demonstrates climate data integration using Python, REST APIs, serverless computing, and cloud storage. The AWS implementation provides a deployed serverless API backed by Amazon S3, while the Azure implementation demonstrates a locally tested Functions prototype.

The project provides practical experience with cloud architecture, data processing, API development, security, and performance testing.

## 13. Repository

GitHub: https://github.com/kuldeepsharma10199-web/green-analysis.git


## 14. References

- AWS Documentation: https://docs.aws.amazon.com/
- Microsoft Azure Functions: https://learn.microsoft.com/azure/azure-functions/
- NIST Cloud Computing: https://www.nist.gov/
- OpenWeatherMap API: https://openweathermap.org/api
- Terraform Documentation: https://developer.hashicorp.com/terraform/docs
=======
# greentech_analysis
# greentech_analysis
>>>>>>> 3a0943b190ec7833805102ea318a083be55e81fa
# green-analysis
