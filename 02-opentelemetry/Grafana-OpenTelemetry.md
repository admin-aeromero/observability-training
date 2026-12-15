
# Grafana OpenTelemetry


## How OpenTelemetry works
OpenTelemetry provides instrumentation libraries and SDKs for instrumenting various programming languages and frameworks.

These libraries produce traces, metrics, and logs in a vendor-neutral standard format that can be forwarded to any OpenTelemetry-compliant monitoring backend.

![alt text](image-2.png)

There are multiple options for setting up an OpenTelementry endpoint with Grafana

* **OpenTelemetry Collector** - The OpenTelemetry Collector, an open source project maintained by the OpenTelemetry community, is an alternative to Grafana Alloy. 
* **OpenTelemetry endpoint in Grafana Cloud** - This is the easiest way to get started, enabling applications to send their metrics, traces, and logs directly to Grafana Cloud.
* **OpenTelemetry Alloy** - Check out Grafana Alloy, Grafana Labs’ open source distribution of the OpenTelemetry Collector. It is 100% OTLP compatible, offers native programmable pipelines for both the OpenTelemetry and Prometheus telemetry formats, and supports metrics, logs, traces, and profiles.

## References

- [Grafana OpenTelemetry documentation](https://grafana.com/oss/opentelemetry/)