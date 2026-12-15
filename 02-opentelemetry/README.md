# 02 - OpenTelemetry

OpenTelemetry (OTel) is an open-source observability framework used to collect, process, and export telemetry data (logs, metrics, and traces) in a single, unified format.

It was developed by the Cloud Native Computing Foundation ( CNCF ) to standardize how telemetry data is collected and sent to observability backends. OpenTelemetry provides vendor-neutral SDKs, APIs, and tools, so your data can be sent to any observability backend for analysis in accordance with OpenTelemetry.

![alt text](image.png)

### How OpenTelemetry Works

OpenTelemetry provides a standardized pipeline for collecting telemetry data and sending it to an observability backend of your choice. It is designed to be vendor-agnostic and extensible.

* **APIs:** language-specific interfaces for generating telemetry data.
* **SDKs:** implement the APIs and manage data processing, batching, and export.
* **Instrumentation:** It can be automatic (without code changes) or manual (custom metrics/events)
* **Exporters:** send processed data to one or more destinations using standard protocols, such as OTLP.


### Basic components of OpenTelemetry
The basic components of OpenTelemetry include the following:

| Component | Purpose | Example of use |
|---|---|---|
| Collector | Receives, processes, and exports telemetry data in various formats, regardless of the provider. | Collect logs, metrics, and traces from Kubernetes clusters before sending them to Elastic. |
| Language SDK | Implements the OpenTelemetry API for a specific programming language. | Use the Python SDK to instrument an application written in Python. |
| Instrumentation libraries | Automatically generate telemetry for popular frameworks and libraries. | Automatically collect HTTP request traces from a web framework. |

These components allow for flexible and standardized data collection, regardless of the choice of backend.

### Benefits of OpenTelemetry
The benefits of OpenTelemetry are data standardization and future-proof flexibility, which translates into better observability, greater efficiency, and lower costs.

1. Standardization

a. Use a single collection method for multiple backends: Elastic, Splunk, Datadog, and more.

b. Reduce pipeline complexity with a single extensible framework for logs, metrics, and traces.

2. Supplier neutrality

a. Switch backends without re-instrumenting applications.

b. Easily adopt new observability tools without needing a complete replacement.

c. Maintain flexibility as your technology stack evolves.

3. Consistent data

a. Maintain easier processing and analysis with a unified common schema.

b. Run analysis, queries, machine learning, and more on data from different sources.
With OpenTelemetry, you get scalability for growth, 


### How to Get started with OpenTelemetry
To get started with OpenTelemetry, begin with one service. Use automatic instrumentation or add the OpenTelemetry SDK for your language, and then send the telemetry data through OTLP to a Collector or directly to your observability back end. Confirm that logs, metrics, and traces arrive and extend the same setup to your other services.

## Directory Structure

```text
02-opentelemetry/
|-- README.md
|-- Elastic-OpenTelemetry.md
|-- Grafana-OpenTelemetry.md
|-- architecture.md
|-- semantic-conventions.md
|-- image.png
|-- image-1.png
|-- image-2.png
|-- collector/
|   |-- README.md
|   `-- otel-collector.yaml
`-- instrumentation/
    |-- dotnet.md
    |-- java.md
    |-- nodejs.md
    `-- python.md
```

## References

https://grafana.com/go/webinar/how-to-instrument-apps-with-otel-and-grafana/?pg=oss-opentelemetry&plcmt=featured-videos-2
https://grafana.com/go/webinar/mastering-code-based-instrumentation-with-opentelemetry-and-grafana/?pg=oss-opentelemetry&plcmt=featured-videos-3

