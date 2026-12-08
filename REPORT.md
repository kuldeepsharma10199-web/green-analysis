# GreenTech Analytics: Multi-Cloud Climate Data Integration

## 1. Introduction

GreenTech Analytics is a multi-cloud climate data integration project developed to collect, process, store, and provide access to historical climate and current weather information. The project uses Python, REST APIs, serverless computing, and cloud storage. It demonstrates the use of Amazon Web Services (AWS) and Microsoft Azure.

The main objective is to develop a prototype that integrates climate datasets with weather information and makes the results accessible through HTTP APIs.

## 2. NIST Cloud Computing Framework

The project applies the NIST Cloud Computing Definition Framework through its essential characteristics and service models.

**On-demand self-service:** AWS Lambda and Amazon S3 provide managed services that can be provisioned and used without manually managing physical infrastructure.

**Broad network access:** The AWS climate API is accessible over HTTPS through Amazon API Gateway. Local Flask and Azure Functions endpoints demonstrate HTTP-based access during development and testing.

**Resource pooling:** AWS manages the underlying infrastructure for Lambda and S3, allowing the application to use shared cloud resources without managing physical servers.

**Rapid elasticity:** Serverless computing allows AWS Lambda to execute in response to incoming API requests. However, the prototype's higher-concurrency tests showed that performance and service limits must also be considered.

**Measured service:** AWS provides usage information and monitoring through CloudWatch and service metrics.

The implemented service model is primarily Platform as a Service (PaaS) and Function as a Service (FaaS), using AWS Lambda and Azure Functions. Amazon S3 provides managed cloud storage. The project uses the public-cloud deployment model for its AWS implementation. The Azure component remained a local prototype.

## 3. Multi-Cloud Architecture and Implementation

The project uses two cloud platforms to demonstrate a multi-cloud design.

### AWS Implementation

The AWS implementation is deployed in the US East (N. Virginia) region.

The historical climate dataset is stored in an Amazon S3 bucket containing 4,641 records. The bucket has public access blocked and server-side encryption enabled.

An AWS Lambda function named `GreenTechClimateAPI` reads the CSV dataset from S3 and prepares a JSON response. Amazon API Gateway exposes this function through an HTTPS REST endpoint.

**Deployed endpoint:**

https://qxs5wuouz4.execute-api.us-east-1.amazonaws.com/climate

The endpoint uses the GET method and successfully returned HTTP 200 responses during testing.

### Azure Implementation

An Azure Functions HTTP-triggered application was developed using Python. It reads the same local climate CSV dataset and returns a JSON response.

The local endpoint is:

http://localhost:7071/api/climate

The Azure function was successfully tested locally using Azure Functions Core Tools. However, it was not deployed to Azure Cloud because an Azure subscription was unavailable during implementation. Therefore, the Azure component is a working local prototype rather than a live cloud deployment.

## 4. Data Integration and Processing

The project integrates historical climate records and current weather information.

Historical climate data is stored in CSV format and processed using Python and Pandas. The application includes CO₂ concentration and temperature datasets, along with a combined climate endpoint.

The combined climate dataset contains 824 records. Its average CO₂ concentration is approximately 361.52 ppm, and its average temperature value is approximately 0.4°C.

The project also integrates the OpenWeatherMap API to retrieve current weather information for a requested city. The API response includes city, temperature, humidity, and weather conditions.

The weather API key is configured through the `WEATHER_API_KEY` environment variable rather than being hardcoded in the application.

AWS Lambda retrieves historical records from S3, while the Azure Functions prototype reads the local CSV dataset. Both functions return JSON responses through HTTP endpoints.

## 5. Scalability and Performance Testing

ApacheBench was used to test the AWS API under different request loads. The Azure Functions endpoint was also tested locally.

| Test | Requests | Concurrency | Successful | Failed |
|---|---:|---:|---:|---:|
| AWS API | 100 | 5 | 100 | 0 |
| AWS API | 200 | 10 | 200 | 0 |
| AWS API | 300 | 20 | 273 | 27 |
| Azure local | 100 | 5 | 100 | 0 |

For the AWS test with 100 requests and concurrency of 5, the average requests per second were approximately 3.70. With 200 requests and concurrency of 10, the rate increased to approximately 7.94 requests per second.

At 300 requests and concurrency of 20, 27 requests failed, including HTTP 503 responses. This indicates that higher-concurrency performance requires further investigation and optimization.

The local Azure test completed 100 requests with no failures and approximately 119.94 requests per second.

These figures must not be interpreted as a direct AWS-versus-Azure cloud performance comparison. AWS was tested through a deployed cloud endpoint, whereas Azure was tested on the local development machine. Different environments and network conditions affect the results.

## 6. Advantages and Limitations of Cloud Providers

### Amazon Web Services

**Advantages:**
- AWS Lambda provides serverless execution without server management.
- Amazon S3 offers scalable object storage.
- API Gateway provides HTTPS-based API access.
- IAM supports access control and least-privilege permissions.
- CloudWatch supports monitoring and logging.

**Limitations:**
- Higher request concurrency resulted in some HTTP 503 failures.
- Cloud usage can incur costs beyond free-tier allowances.
- Serverless execution and API integration require configuration and monitoring.

### Microsoft Azure

**Advantages:**
- Azure Functions supports event-driven serverless applications.
- Python-based HTTP-triggered functions can expose REST endpoints.
- Functions Core Tools supports local development and testing.
- Azure provides integration with other managed services.

**Limitations:**
- Cloud deployment could not be completed without an Azure subscription.
- The prototype currently uses local CSV storage.
- Live cloud performance and deployment behavior remain unverified.

## 7. Security Considerations

The AWS S3 bucket has public access blocked and server-side encryption enabled. IAM permissions allow the Lambda function to access the required S3 object. API keys for weather integration are configured through environment variables. Sensitive configuration files and credentials are excluded from the Git repository using `.gitignore`.

The AWS API is exposed through an HTTPS endpoint. The local Azure prototype uses HTTP for development and testing. OAuth authentication was not implemented and remains a possible future enhancement.

## 8. Conclusion and Future Improvements

GreenTech Analytics demonstrates the integration of climate data and weather information using Python, REST APIs, AWS serverless services, and an Azure Functions prototype. The AWS implementation provides a live API backed by Amazon S3, while Azure demonstrates local serverless function development.

The project covers the NIST cloud characteristics, service models, data processing, API integration, security, and performance testing.

Future improvements include deploying Azure Functions to an Azure subscription, implementing secure cloud-to-cloud communication, adding OAuth authentication, improving high-concurrency API performance, and expanding monitoring and visualization.

## 9. Deployment Evidence

The GitHub repository contains the source code, README, API documentation, architecture diagram, and screenshots of implementation and testing.

**GitHub Repository:**  
https://github.com/kuldeepsharma10199-web/green-analysis.git




**AWS API:**  
https://qxs5wuouz4.execute-api.us-east-1.amazonaws.com/climate

Screenshots are available in the `screenshots/` directory.

## 10. References

1. NIST – The NIST Definition of Cloud Computing: https://www.nist.gov/
2. AWS Documentation: https://docs.aws.amazon.com/
3. Microsoft Azure Functions Documentation: https://learn.microsoft.com/azure/azure-functions/
4. OpenWeatherMap API: https://openweathermap.org/api
5. Terraform Documentation: https://developer.hashicorp.com/terraform/docs
