# Elastic OpenTelemetry

Elastic OpenTelemetry is an open-source ecosystem of OpenTelemetry distributions tailored to Elastic. They include a customized OpenTelemetry Collector and several OpenTelemetry Language SDKs.

## How it fits together

An application uses an OpenTelemetry SDK or an instrumentation library to generate telemetry. It can export telemetry directly to a backend or send it through an OpenTelemetry Collector. The Collector can receive, process, and route telemetry before exporting it.

![OpenTelemetry language SDKs and Collector components](./image-1.png)

| Component | Role |
|---|---|
| OpenTelemetry language SDK or instrumentation library | Generates traces, metrics, and logs from an application. |
| OpenTelemetry Collector | Receives, processes, and exports telemetry. It can be deployed as an agent near an application or as a shared gateway. |
| Elastic Observability | Ingests and helps users explore and analyze telemetry. |



## Elastc OpenTelemetry Demo

Explore the [Elastic OpenTelemetry Demo](https://github.com/elastic/opentelemetry-demo) for an example application and observability workflow.


## References

- [Elastic OpenTelemetry documentation](https://www.elastic.co/docs/reference/opentelemetry)
- [Elastic OpenTelemetry Demo](https://github.com/elastic/opentelemetry-demo)