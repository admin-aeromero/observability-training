# Elastic Observability Training

## OpenTelemetry Custom Metrics

### Objective

Generate custom application metrics using Python
and OpenTelemetry, export them to Elastic Cloud
Hosted, and analyze them using Kibana.

## Prerequisites

- Elastic Cloud Hosted
- Configured Elastic APM OTLP endpoint
- APM ingestion API Key
- Python 3.10+

## Project Files

- requirements.txt
- app.py
- .env
- README.md

## Installation

Create a Python virtual environment.

Install dependencies:

pip install -r requirements.txt

## Configuration

Update .env with:

- OTEL_SERVICE_NAME
- OTEL_ENVIRONMENT
- ELASTIC_OTLP_ENDPOINT
- ELASTIC_APM_API_KEY

## Execution

Run:

python app.py

## Validation

1. Open Kibana.
2. Navigate to Discover.
3. Select the metrics data view.
4. Filter by service name.
5. Verify incoming metrics.

## Training Exercises

1. Performance Monitoring
2. Error Monitoring
3. Business Observability

## Expected Learning Outcomes

- Understand OpenTelemetry custom metrics.
- Export telemetry to Elastic Cloud Hosted.
- Explore metrics using Kibana.
- Build observability dashboards.
- Apply SRE monitoring practices.